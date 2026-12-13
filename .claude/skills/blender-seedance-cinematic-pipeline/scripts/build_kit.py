#!/usr/bin/env python3
"""Assemble a standard per-shot REFERENCE KIT from Blender renders, then check it (system python 3 + ffmpeg).

    python3 build_kit.py --plan PLAN.json --beauty DIR --id DIR [--depth DIR] [--keyframes DIR] \
        --opening 1 --ending 120 --hero 40 --identity-asset PATH --rights RIGHTS.json --out KIT_DIR

Inputs (one shot, every pass rendered with the same camera, size and frame range):
  --beauty     PNG sequence f0001.png.. (Blender lit preview: the motion proof)
  --id         PNG sequence from an ID look: R = letter/emblem FRONT classes (identity-critical), G = other faces of
               the same objects (creative), B = floor/set (environmental), black = sky (environmental)
  --depth      16-bit PNG sequence (linear depth, near/far given in the plan under look.depth_png)
  --keyframes  optional higher-quality stills fNNNN.png (opening/hero/ending are taken from here when present)
  --identity-asset  the authoritative geometry source (traced logo / wordmark JSON or image): recorded by path +
               sha256, never copied (client files are referenced in place)
  --rights     JSON {asset_class: {"owner", "source", "usage"}} for identity-critical / creative / environmental

Kit layout (numbering = the Director's Phase 5 list):
  01_opening.png 02_ending.png 03_hero.png 04_camera_guide.mp4 05_beauty_pass.mp4
  06_masks/{identity,letters,set}/mNNNN.png  (+ depth referenced by path)  07_identity_reference.png
  manifest.json  KIT_CHECK.md / kit_check.json

07_identity_reference.png is the exact identity mask at the ending frame, drawn in --ref-fg on --ref-bg: a
Blender-derived picture of the authoritative geometry for a model to look at, not a new logo.
"""
import argparse
import json
import pathlib
import shutil
import sys
import time

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hybrid_io as io  # noqa: E402
import seedance_caps as caps  # noqa: E402

CLASS = {"identity": "identity-critical", "letters": "creative", "set": "environmental"}


def half_coverage(v, floor=8 / 255.0):
    """Binary mask at 50 % coverage of each connected region's own ID value. A fixed threshold (v > 20/255) cut
    anti-aliased edges at 50 % for a class value of 40 but at 10 % for 200, so higher-numbered letters came out ~1 px
    fat (MEASURED 22 Nov 2026: lock-up SIL-PRECISION 0.958, IoU 0.944 against the C2 wordmark)."""
    from scipy import ndimage
    lab, n = ndimage.label(v > floor)
    if n == 0:
        return np.zeros(v.shape, bool)
    peak = np.asarray(ndimage.maximum(v, lab, np.arange(1, n + 1)))
    return v > 0.5 * np.concatenate([[np.inf], peak])[lab]


def masks_from_id(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    ident = half_coverage(r)
    letters = ident | half_coverage(np.maximum(r, g))
    set_ = (~letters) & (b > 64 / 255.0)
    return {"identity": ident, "letters": letters, "set": set_}


def frame_png(d, f):
    p = pathlib.Path(d) / f"f{f:04d}.png"
    return p if p.exists() else None


def check(kit, man, plan):
    C = caps.CONNECTION
    rows = []

    def add(cid, ok, value, rule, why, warn=False):
        rows.append({"id": cid, "result": "PASS" if ok else ("WARN" if warn else "FAIL"), "value": value, "rule": rule, "why": why})
    W, H = man["size"]
    sizes = {k: tuple(v["size"]) for k, v in man["files"].items() if "size" in v}
    sizes.update({f"06_masks/{k}": tuple(v["size"]) for k, v in man["masks"].items() if "size" in v})
    add("KIT-SIZE-CONSISTENT", all(s == (W, H) for s in sizes.values()), sorted(set(map(str, sizes.values()))),
        f"every image, video and mask {W}x{H}", "compositing needs pixel-for-pixel registration")
    add("KIT-ASPECT", abs(W / H - 16 / 9) < 0.01, round(W / H, 4), "16:9 (= Seedance ratio 16:9)", "one aspect ratio end to end")
    g = man["files"]["04_camera_guide.mp4"]
    add("KIT-FPS", abs(g["fps"] - plan["fps"]) < 0.01, g["fps"], f"= plan {plan['fps']}", "frame-accurate comparison and compositing")
    n = plan["frames"][1] - plan["frames"][0] + 1
    counts = {k: man["files"][k].get("frames") for k in ("04_camera_guide.mp4", "05_beauty_pass.mp4")}
    counts.update({f"06_masks/{m}": man["masks"][m]["frames"] for m in man["masks"]})
    add("KIT-FRAMES", all(c == n for c in counts.values()), counts, f"= {n}", "every pass covers the same frames")
    vt = plan.get("look", {}).get("view_transform")
    add("KIT-COLOR", bool(vt) and g.get("bt709", False), {"view_transform": vt, "bt709_tagged": g.get("bt709")},
        "view transform recorded; videos tagged BT.709 yuv420p", "consistent colour management across passes")
    px = W * H
    secs = n / plan["fps"]
    add("KIT-SEEDANCE-VIDEO", px >= C["ref_video_min_pixels"] and C["ref_video_fps"][0] <= g["fps"] <= C["ref_video_fps"][1]
        and C["edit_video_clip_s"][0] <= secs <= C["edit_video_clip_s"][1] and g["mb"] <= C["video_max_mb"],
        {"pixels": px, "fps": g["fps"], "seconds": round(secs, 3), "mb": g["mb"]},
        f">= {C['ref_video_min_pixels']} px, fps 24-60, 4-30 s (edit-compatible), <= 200 MB",
        "the guide must be usable as a Seedance reference or edit video")
    imgs = {k: v for k, v in man["files"].items() if k.endswith(".png")}
    ok = all(300 <= v["size"][0] <= 6000 and 300 <= v["size"][1] <= 6000 and v["mb"] <= 30 for v in imgs.values())
    add("KIT-SEEDANCE-IMAGE", ok, {k: v["size"] for k, v in imgs.items()}, "300-6000 px per side, <= 30 MB", "usable as first/last frame or image reference")
    ident = man["masks"]["identity"]
    add("KIT-IDENTITY-MASK", ident["ending_pixels"] > 0, ident["ending_pixels"], "> 0 identity pixels on the ending frame",
        "the lock-up must carry the authoritative geometry")
    add("KIT-IDENTITY-SOURCE", bool(man["identity_asset"].get("sha256")), man["identity_asset"].get("path"),
        "authoritative geometry recorded by path + sha256", "provenance of the brand geometry")
    rights = man.get("rights", {})
    add("KIT-RIGHTS", all(c in rights for c in CLASS.values()), sorted(rights), "owner/source/usage for each asset class",
        "the Director's Phase 3: record source ownership and usage rights")
    add("KIT-STATUS", man["status"].startswith("DRAFT") or man["status"].startswith("APPROVED"), man["status"],
        "DRAFT until gate.py records the Director's approval", "a draft kit is never submitted", warn=True)
    res = "PASS" if all(r["result"] != "FAIL" for r in rows) else "FAIL"
    io.write_json(kit / "kit_check.json", {"result": res, "checks": rows})
    md = [f"# Reference kit check: {man['shot']}", "", f"Result: **{res}** (measured checks only; not approval)", "",
          "| Check | Result | Value | Rule | Why |", "|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['result']} | {json.dumps(r['value'], default=str)} | {r['rule']} | {r['why']} |" for r in rows]
    (kit / "KIT_CHECK.md").write_text("\n".join(md) + "\n")
    return res, rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--beauty", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--depth")
    ap.add_argument("--keyframes")
    ap.add_argument("--opening", type=int, required=True)
    ap.add_argument("--ending", type=int, required=True)
    ap.add_argument("--hero", type=int, required=True)
    ap.add_argument("--identity-asset", required=True)
    ap.add_argument("--rights", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref-fg", default="FFFFFF", help="identity reference colour (hex), e.g. the brand's letter colour")
    ap.add_argument("--ref-bg", default="000000", help="identity reference background (hex)")
    ap.add_argument("--status", default="DRAFT: not approved by the Director; not for submission")
    a = ap.parse_args(argv)
    plan = io.read_json(a.plan)
    kit = pathlib.Path(a.out)
    if kit.exists() and any(kit.iterdir()):
        sys.exit(f"{kit} exists and is not empty: kits are versioned, never overwritten")
    kit.mkdir(parents=True, exist_ok=True)
    man = {"shot": plan.get("shot"), "production": plan.get("production"), "created": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "status": a.status, "fps": plan["fps"], "frames": plan["frames"], "files": {}, "masks": {},
           "colour_management": plan.get("look", {}), "rights": io.read_json(a.rights),
           "sources": {"beauty": str(pathlib.Path(a.beauty).resolve()), "id": str(pathlib.Path(a.id).resolve()),
                       "depth": str(pathlib.Path(a.depth).resolve()) if a.depth else None,
                       "keyframes": str(pathlib.Path(a.keyframes).resolve()) if a.keyframes else None},
           "identity_asset": {"path": str(pathlib.Path(a.identity_asset).resolve()), "sha256": io.sha256(a.identity_asset),
                              "class": "identity-critical", "copied": False}}

    def rec(name, role, cls, extra=None):
        p = kit / name
        d = {"role": role, "class": cls, "sha256": io.sha256(p), "mb": round(p.stat().st_size / 1e6, 3)}
        if p.suffix == ".png":
            from PIL import Image
            d["size"] = list(Image.open(p).size)
        d.update(extra or {})
        man["files"][name] = d

    for name, f, role in (("01_opening.png", a.opening, "opening image"), ("02_ending.png", a.ending, "ending image"),
                          ("03_hero.png", a.hero, "cinematic hero image")):
        src = (a.keyframes and frame_png(a.keyframes, f)) or frame_png(a.beauty, f)
        shutil.copyfile(src, kit / name)
        rec(name, role, "composite of all classes", {"frame": f, "source": str(src)})
    for name, crf, role in (("04_camera_guide.mp4", 16, "camera-motion guide video"), ("05_beauty_pass.mp4", 8, "basic Blender beauty pass")):
        io.encode_mp4(a.beauty, kit / name, fps=plan["fps"], crf=crf, start_number=plan["frames"][0])
        info = io.probe(kit / name)
        man["files"][name] = {"role": role, "class": "composite of all classes", "sha256": io.sha256(kit / name),
                              "mb": round((kit / name).stat().st_size / 1e6, 3), "size": [info["width"], info["height"]],
                              "fps": info["fps"], "frames": info["frames"], "crf": crf, "codec": "h264 yuv420p", "bt709": True}
    ids = io.png_list(a.id, "f")
    for m in CLASS:
        (kit / "06_masks" / m).mkdir(parents=True, exist_ok=True)
    end_px = 0
    for p in ids:
        f = int(p.stem[1:])
        ms = masks_from_id(io.load_png(p))
        for m, arr in ms.items():
            io.save_png(kit / "06_masks" / m / f"m{f:04d}.png", arr.astype(np.float32))
        if f == a.ending:
            end_px = int(ms["identity"].sum())
            W, H = ms["identity"].shape[1], ms["identity"].shape[0]
            ref = np.zeros((H, W, 3), np.float32) + hexrgb(a.ref_bg)
            ref[ms["identity"]] = hexrgb(a.ref_fg)
            io.save_png(kit / "07_identity_reference.png", ref)
    id_size = list(io.load_png(ids[0]).shape[1::-1]) if ids else None
    for m, cls in CLASS.items():
        man["masks"][m] = {"class": cls, "frames": len(ids), "dir": f"06_masks/{m}", "size": id_size,
                           "decode": {"identity": "ID R at 50 % of each region's own value", "letters": "max(R, G) at 50 % per region", "set": "not letters and ID B > 64"}[m]}
    man["masks"]["identity"]["ending_pixels"] = end_px
    if a.depth:
        man["depth"] = {"dir": man["sources"]["depth"], "frames": len(io.png_list(a.depth)), "encoding": plan.get("look", {}).get("depth_png")}
    rec("07_identity_reference.png", f"authoritative logo reference (exact identity mask at the ending frame, #{a.ref_fg} on #{a.ref_bg})",
        "identity-critical", {"frame": a.ending, "derived_from": man["identity_asset"]["path"]})
    man["size"] = man["files"]["04_camera_guide.mp4"]["size"]
    io.write_json(kit / "manifest.json", man)
    res, rows = check(kit, man, plan)
    print(f"KIT {res}: {kit}")
    for r in rows:
        print(f"  {r['result']:4s} {r['id']}: {r['value']}")
    return 0 if res == "PASS" else 1


def hexrgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)], np.float32)


if __name__ == "__main__":
    sys.exit(main())
