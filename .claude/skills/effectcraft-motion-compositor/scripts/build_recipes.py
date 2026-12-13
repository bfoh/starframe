#!/usr/bin/env python3
"""Build, render and measure the six STARFRAME EffectCraft recipes (demo projects, not production assets).

    python3 build_recipes.py [--out sandbox/effectcraft/recipes] [--only R01,R04] [--src sandbox/effectcraft/testB/src]

For each recipe: builds the comp through the headless MCP (confined: read STARFRAME, write sandbox +
productions), saves RNN_name/project.ecproj, logs every MCP call with its reply (commands.json), renders
with the CLI to preview.mp4 (H.264, 24 fps, normal speed) and frames/RNN_*.png, then measures it
(qc.json / qc.md). Placeholder text only: no client logo is used or stored here.

Assets: the Test B Blender passes (bevelled block, camera move): SRC/beauty/f%04d.png (RGBA straight) and
SRC/mist/mist%04d.png (16-bit depth). Render them first with sandbox/effectcraft/testB/blender_src.py.
"""
import argparse
import json
import pathlib
import subprocess
import sys
import time

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mcp_client import Mcp, text_of, ROOT, CLI  # noqa: E402

NAVY = "#080E27"


class Session:
    def __init__(self, folder):
        self.folder = folder
        self.log = []
        self.m = Mcp()

    def call(self, tool, args):
        t0 = time.time()
        res = self.m.call(tool, args)
        txt = text_of(res)
        err = bool(res.get("isError")) if isinstance(res, dict) else False
        self.log.append({"tool": tool, "args": args, "seconds": round(time.time() - t0, 3), "is_error": err,
                         "reply": txt[:3000]})
        if err:
            raise RuntimeError(f"{tool} {json.dumps(args)[:300]} -> {txt[:400]}")
        try:
            return json.loads(txt)
        except Exception:
            return txt

    def ex(self, cmd, **p):
        return self.call("execute_command", {"command": cmd, "params": p})

    def close(self):
        self.m.close()
        json.dump(self.log, open(self.folder / "commands.json", "w"), indent=1)


def import_seq(s, path):
    r = s.ex("file.import", paths=[str(path)], sequence=True, frameRate=24)
    return r["items"][0]


def comp(s, name, dur):
    return s.ex("comp.new", name=name, width=960, height=540, frameRate=24, duration=dur, background=NAVY,
                open=True)["comp"]


def key(s, layer, path, keys, interp="easyEase"):
    return s.call("add_keyframe", {"layer": layer, "path": path, "interpolation": interp, "keys": keys})


def eff(s, layer, effect, values=None):
    return s.call("add_effect", {"layer": layer, "effect": effect, "values": values or {}})


def render(folder, project, comp_name, tag):
    out = {}
    t0 = time.time()
    r1 = subprocess.run([CLI, "--project", str(project), "render", "--comp", comp_name, "--out",
                         str(folder / "preview.mp4"), "--format", "h264"], capture_output=True, text=True)
    out["mp4_seconds"] = round(time.time() - t0, 2)
    (folder / "frames").mkdir(exist_ok=True)
    t0 = time.time()
    r2 = subprocess.run([CLI, "--project", str(project), "render", "--comp", comp_name, "--out",
                         str(folder / "frames" / f"{tag}.png"), "--format", "png", "--channels", "rgb"],
                        capture_output=True, text=True)
    out["png_seconds"] = round(time.time() - t0, 2)
    out["ok"] = r1.returncode == 0 and r2.returncode == 0
    out["stderr"] = (r1.stderr + r2.stderr)[-600:]
    return out


def frames(folder, tag):
    return sorted((folder / "frames").glob(f"{tag}_*.png"))


def lum(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(float) @ [0.2126, 0.7152, 0.0722]


def src_alpha(src, k):
    return np.asarray(Image.open(src / "beauty" / f"f{k:04d}.png"))[..., 3] / 255.0


# ------------------------------------------------------------------ recipes

def r01(s, src, folder):
    """Cinematic metallic highlight: a Light Sweep travels across the modelled block, inside its alpha only."""
    beauty = import_seq(s, src / "beauty" / "f0001.png")
    s.ex("file.interpretFootage", item=beauty, alpha="straight")
    comp(s, "R01_metallic_highlight", 2)
    s.ex("layer.addItem", item=beauty)
    # Light Sweep's center is in LAYER PIXELS (probe: [480,270] puts it mid-frame; [0.5,0.5] is the corner).
    # v1 keyed normalised values and the sweep only grazed a corner.
    eff(s, "#1", "ec.generate.cclightsweep", {"direction": -30.0, "width": 60.0, "sweepIntensity": 10.0,
                                               "edgeIntensity": 12.0, "lightColor": [1.0, 0.88, 0.7, 1.0]})
    # v4 (10/12): clip 0.27 %, peak lift 22 levels. v2 28/35 clipped 6.4 %, v3 16/20 clipped 2.7 % (QC limit 1 %)
    key(s, "#1", "effects/#1/center", [{"time": 0.25, "value": [-150, 270]}, {"time": 1.6, "value": [1110, 270]}])
    return "R01_metallic_highlight"


def r02(s, src, folder):
    """Premium typography reveal: linear wipe + opacity + 8 px rise; tracking and size never animate."""
    comp(s, "R02_typography_reveal", 2.5)
    s.ex("layer.newText", text="WORDMARK", name="Wordmark", position=[480, 290], size=96, fill="#F7F6F2", tracking=120)
    # angle 270: reveals left to right, in reading order (v1 at 90 deg showed the K first)
    eff(s, "Wordmark", "ec.transition.linearwipe", {"angle": 270.0, "feather": 60.0})
    key(s, "Wordmark", "effects/#1/completion", [{"time": 0.2, "value": 100}, {"time": 1.3, "value": 0}])
    key(s, "Wordmark", "transform/opacity", [{"time": 0.2, "value": 0}, {"time": 0.9, "value": 100}])
    key(s, "Wordmark", "transform/position", [{"time": 0.2, "value": [480, 298]}, {"time": 1.4, "value": [480, 290]}],
        "easyEaseOut")
    # static twin (hidden) for the end-frame check
    comp(s, "R02_static_reference", 2.5)
    s.ex("layer.newText", text="WORDMARK", name="Wordmark", position=[480, 290], size=96, fill="#F7F6F2", tracking=120)
    return "R02_typography_reveal"


def r03(s, src, folder):
    """Atmospheric compositing: depth haze through the mist pass + a faint top light; subject stays clear."""
    beauty = import_seq(s, src / "beauty" / "f0001.png")
    mist = import_seq(s, src / "mist" / "mist0001.png")
    s.ex("file.interpretFootage", item=beauty, alpha="straight")
    comp(s, "R03_atmosphere", 2)
    s.ex("layer.addItem", item=beauty)
    s.ex("layer.addItem", item=mist)
    s.ex("layer.newSolid", name="DepthHaze", color="#1A2A5C", width=960, height=540)
    s.call("set_property", {"layer": "DepthHaze", "path": "transform/opacity", "value": 22})
    c = s.call("get_comp", {})
    mist_id = next(l["id"] for l in c["layers"] if l["name"].startswith("mist"))
    s.ex("layer.setTrackMatte", layer="DepthHaze", matte=mist_id, kind="luma")
    s.ex("layer.newSolid", name="TopLight", color="#000000", width=960, height=540)
    eff(s, "TopLight", "ec.generate.gradientramp", {"start": [0.5, 0.0], "startColor": [0.55, 0.6, 0.75, 1.0],
                                                    "end": [0.5, 0.6], "endColor": [0.0, 0.0, 0.0, 1.0]})
    s.ex("layer.setBlendMode", layers=["TopLight"], mode="Screen")
    s.call("set_property", {"layer": "TopLight", "path": "transform/opacity", "value": 12})
    return "R03_atmosphere"


def r04(s, src, folder):
    """Precision brand lockup: emblem, wordmark, supporting line, final highlight; exact end positions."""
    comp(s, "R04_brand_lockup", 3)
    # v1: the emblem's lower edge crossed the wordmark (rect centre measured ~232 px for position 200);
    # layout moved apart, measured again in qc (end positions)
    s.ex("layer.newShape", kind="rounded", name="Emblem", size=[240, 110], fill=None, stroke="#E7AF55",
         strokeWidth=5, position=[480, 150])
    s.ex("layer.newText", text="WORDMARK", name="Wordmark", position=[480, 360], size=84, fill="#F7F6F2", tracking=100)
    s.ex("layer.newText", text="SUPPORTING LINE", name="Support", position=[480, 425], size=24, fill="#E7AF55",
         tracking=400)
    key(s, "Emblem", "transform/scale", [{"time": 0.0, "value": [94, 94]}, {"time": 0.9, "value": [100, 100]}])
    key(s, "Emblem", "transform/opacity", [{"time": 0.0, "value": 0}, {"time": 0.6, "value": 100}])
    eff(s, "Wordmark", "ec.transition.linearwipe", {"angle": 270.0, "feather": 50.0})
    key(s, "Wordmark", "effects/#1/completion", [{"time": 0.5, "value": 100}, {"time": 1.4, "value": 0}])
    key(s, "Support", "transform/opacity", [{"time": 1.2, "value": 0}, {"time": 1.8, "value": 100}])
    # final highlight: sweep on a comp-size precomp of the wordmark, so its center is in comp pixels
    s.ex("layer.precompose", layers=["Wordmark"], name="Wordmark_pre", mode="move")
    eff(s, "Wordmark_pre", "ec.generate.cclightsweep", {"direction": -25.0, "width": 40.0, "sweepIntensity": 40.0,
                                                        "edgeIntensity": 50.0, "lightColor": [1.0, 0.88, 0.7, 1.0]})
    key(s, "Wordmark_pre", "effects/#1/center", [{"time": 1.8, "value": [150, 340]}, {"time": 2.6, "value": [810, 340]}])
    return "R04_brand_lockup"


def r05(s, src, folder):
    """Colour and contrast finishing on an adjustment layer; brand swatches graded too, to measure the shift."""
    beauty = import_seq(s, src / "beauty" / "f0001.png")
    s.ex("file.interpretFootage", item=beauty, alpha="straight")
    comp(s, "R05_grade", 2)
    s.ex("layer.addItem", item=beauty)
    for i, (n, c) in enumerate((("SwRed", "#E82236"), ("SwGold", "#E7AF55"), ("SwWhite", "#F7F6F2"),
                                ("SwNavy", "#101A40"))):
        s.ex("layer.newSolid", name=n, color=c, width=60, height=40)
        s.call("set_property", {"layer": n, "path": "transform/position", "value": [60 + i * 80, 500]})
    s.ex("layer.newAdjustment")
    eff(s, "#1", "ec.color.curves", {"rgb": "0,0 0.2,0.18 0.8,0.82 1,1"})
    eff(s, "#1", "ec.stylize.ccvignette", {"amount": 12})
    return "R05_grade"


def r06(s, src, folder):
    """Motion-graphics transition: clip B opens through a rounded 'portal' rectangle that grows from centre."""
    beauty = import_seq(s, src / "beauty" / "f0001.png")
    s.ex("file.interpretFootage", item=beauty, alpha="straight")
    comp(s, "R06_portal_transition", 2)
    s.ex("layer.addItem", item=beauty)
    s.ex("layer.newSolid", name="ClipB", color="#101A40", width=960, height=540)
    eff(s, "ClipB", "ec.generate.gradientramp", {"start": [0.5, 0.0], "startColor": [0.10, 0.12, 0.25, 1.0],
                                                 "end": [0.5, 1.0], "endColor": [0.02, 0.03, 0.08, 1.0]})
    s.ex("layer.newText", text="NEXT", name="ClipBTitle", position=[480, 290], size=64, fill="#F7F6F2", tracking=300)
    s.ex("layer.precompose", layers=["ClipB", "ClipBTitle"], name="ClipB_pre", mode="move")
    s.ex("layer.newShape", kind="rounded", name="Portal", size=[192, 108], fill="#FFFFFF", position=[480, 270])
    s.ex("layer.setTrackMatte", layer="ClipB_pre", matte="Portal", kind="alpha")
    key(s, "Portal", "transform/scale", [{"time": 0.5, "value": [0, 0]}, {"time": 1.25, "value": [560, 560]}])
    return "R06_portal_transition"


RECIPES = {"R01": ("metallic_highlight", r01), "R02": ("typography_reveal", r02), "R03": ("atmosphere", r03),
           "R04": ("brand_lockup", r04), "R05": ("grade", r05), "R06": ("portal_transition", r06)}


# ------------------------------------------------------------------ QC

def qc(rid, folder, src, s_log):
    q = {}
    fr = frames(folder, rid)
    q["frames"] = len(fr)
    if not fr:
        return q
    if rid in ("R01", "R03", "R05", "R06"):
        # compare against the Blender beauty over navy (passthrough) frame by frame
        bg = np.array([8, 14, 39], float)
        diffs_out, clip_in, rng = [], [], []
        for i, p in enumerate(fr):
            a = np.asarray(Image.open(src / "beauty" / f"f{i + 1:04d}.png")).astype(float)
            rgb, al = a[..., :3], a[..., 3:] / 255.0
            ref = rgb * al + bg * (1 - al)
            e = np.asarray(Image.open(p).convert("RGB")).astype(float)
            outside = al[..., 0] < 0.01
            diffs_out.append(np.abs(e - ref)[outside].mean() if outside.any() else 0.0)
            inside = al[..., 0] > 0.99
            le = e @ [0.2126, 0.7152, 0.0722]
            lr = ref @ [0.2126, 0.7152, 0.0722]
            clip_in.append(float((le[inside] >= 254).mean()) if inside.any() else 0.0)
            if inside.any():
                rng.append((np.percentile(le[inside], 95) - np.percentile(le[inside], 5)) /
                           max(1e-6, np.percentile(lr[inside], 95) - np.percentile(lr[inside], 5)))
        q["mean_change_outside_object_levels"] = round(float(np.mean(diffs_out)), 3)
        q["max_clipped_share_inside_object"] = round(float(np.max(clip_in)), 4)
        q["subject_contrast_ratio_vs_source"] = round(float(np.min(rng)), 3) if rng else None
    if rid == "R02":
        st = folder / "static_end.png"
        if st.exists():
            d = np.abs(lum(fr[-1]) - lum(st))
            q["end_frame_vs_static_max_levels"] = round(float(d.max()), 2)
            q["end_frame_vs_static_mean_levels"] = round(float(d.mean()), 4)
        q["first_frame_max_luma"] = round(float(lum(fr[0]).max()), 1)
    if rid == "R04":
        q["end_values"] = s_log.get("end_values")
    if rid == "R05":
        e = np.asarray(Image.open(fr[24]).convert("RGB")).astype(float) / 255.0
        from skimage.color import rgb2lab, deltaE_ciede2000
        sw = {"SwRed": "#E82236", "SwGold": "#E7AF55", "SwWhite": "#F7F6F2", "SwNavy": "#101A40"}
        out = {}
        for i, (n, hx) in enumerate(sw.items()):
            x, y = 60 + i * 80, 500
            got = e[y - 10:y + 10, x - 20:x + 20].reshape(-1, 3).mean(0)
            want = np.array([int(hx[k:k + 2], 16) for k in (1, 3, 5)]) / 255.0
            out[n] = round(float(deltaE_ciede2000(rgb2lab(want[None, None]), rgb2lab(got[None, None]))[0, 0]), 2)
        q["brand_swatch_deltaE2000"] = out
    if rid == "R06":
        q["mean_luma_by_frame"] = [round(float(lum(p).mean()), 1) for p in fr[::4]]
    return q


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(ROOT / "sandbox/effectcraft/recipes"))
    ap.add_argument("--src", default=str(ROOT / "sandbox/effectcraft/testB/src"))
    ap.add_argument("--only")
    a = ap.parse_args()
    out, src = pathlib.Path(a.out), pathlib.Path(a.src)
    want = a.only.split(",") if a.only else list(RECIPES)
    summary = {}
    for rid in want:
        name, fn = RECIPES[rid]
        folder = out / f"{rid}_{name}"
        folder.mkdir(parents=True, exist_ok=True)
        s = Session(folder)
        info = {"recipe": rid, "name": name, "doc": fn.__doc__}
        try:
            s.call("open_project", {"new": True})
            comp_name = fn(s, src, folder)
            if rid == "R04":
                info["end_values"] = {ly: {p: s.call("get_property", {"layer": ly, "path": p, "time": 2.99})["value"]
                                           for p in ("transform/position", "transform/scale", "transform/opacity")}
                                      for ly in ("Emblem", "Wordmark_pre", "Support")}
            if rid == "R02":
                s.call("render_frame", {"comp": "R02_static_reference", "time": 2.49, "inline": False, "max_side": 0,
                                        "path": str(folder / "static_end.png")})
            s.call("save_project", {"path": str(folder / "project.ecproj")})
            info["build_ok"] = True
        except Exception as e:
            info["build_ok"] = False
            info["error"] = repr(e)[:800]
        finally:
            s.close()
        if info["build_ok"]:
            info["render"] = render(folder, folder / "project.ecproj", comp_name, rid)
            info["qc"] = qc(rid, folder, src, info)
        json.dump(info, open(folder / "qc.json", "w"), indent=1, default=str)
        summary[rid] = {k: info.get(k) for k in ("build_ok", "error", "render", "qc")}
        print(rid, name, "build", info["build_ok"], info.get("error", "")[:200], json.dumps(info.get("qc"))[:400])
    json.dump(summary, open(out / "recipes_summary.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
