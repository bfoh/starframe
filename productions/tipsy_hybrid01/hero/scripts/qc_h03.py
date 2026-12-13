"""H03 QC (Director's H02 revision order, §8): measure H02 (original) and H03 (revised) keyframes the same way.

    python3 scripts/qc_h03.py [VERSION]  (run from hero/; default v1)

For each frame: masks from the ID pass (R only = front, R+G = bevel, G only = sides; per-glyph R level
T 111, I 152, P 183, S 208, Y 229 in sRGB), light_qc on the letters and on the bevels (--gold), and these
direct measurements (Rec.709 luma on the sRGB-encoded frame, 0..1):
  front    median / p5 / p95 luma, clip fraction (any channel >= 0.98), median RGB, top-vs-bottom gradient
           (C: per glyph, median of the top 15 % of the glyph's front rows vs the bottom 15 %)
  bevel    median luma, clip fraction (any channel >= 0.98), hue / saturation (light_qc --gold)
  sides    median luma (dark metallic sidewalls); separation ratios front:bevel:side
  env      everything that is not a letter: mean RGB, median luma, blue-minus-red (navy vs beige)
  C only   floor reflection under the word (rows base+4 .. base+80): mean luma / front median; red excess
           max(R - (G+B)/2) p99.9 under the T; seam = largest row-to-row luma step within +-12 rows of the
           base in letter-free columns; silhouette vs the projected C2 target (silhouette_compare)
  B only   visible front pixels per glyph (readability proxy) and the floor/haze horizon step
Writes qc/H03_qc.json and qc/H03_QC_REPORT_DATA.md. Nothing is approved by this script.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
LQC = ROOT / ".claude/skills/cinematic-lighting-vfx/scripts/light_qc.py"
SIL = ROOT / ".claude/skills/studio-identity-typography/scripts/silhouette_compare.py"
GLYPH_R = {"T": 111, "I": 152, "P": 183, "S": 208, "Y": 229}
T_ID = 30

V = sys.argv[1] if len(sys.argv) > 1 else "v1"
# A3 smoothing proposal renders. C2_smooth_v1 renders are INVALID (bevel inset crossings filled the S's bays); the
# valid proposal is C2_smooth_v2, rendered as H03_{A,C}_{V}_geomS2 (render_h03_geomS2.sh)
SM_SET = "C2_smooth_v2"
SM_A, SM_C = f"H03_A_{V}_geomS2", f"H03_C_{V}_geomS2"
FRAMES = {
    "A": {"H02": ("renders/A_v2/A_0001.png", "renders/A_v2_id/A_0001.png"),
          "H03": (f"renders/H03_A_{V}/A_0001.png", f"renders/H03_A_{V}_id/A_0001.png"),
          "H03_smooth": (f"renders/{SM_A}/A_0001.png", f"renders/{SM_A}_id/A_0001.png")},
    "B": {"H02": ("renders/B_v1/B_0001.png", "renders/B_v1_id2/B_0001.png"),
          "H03": (f"renders/H03_B_{V}/B_0001.png", f"renders/H03_B_{V}_id/B_0001.png")},
    "C": {"H02": ("renders/C_v3/C_0001.png", "renders/C_v3_id/C_0001.png"),
          "H03": (f"renders/H03_C_{V}/C_0001.png", f"renders/H03_C_{V}_id/C_0001.png")},
}


def load(p):
    return np.asarray(Image.open(HERE / p).convert("RGB")).astype(float) / 255.0


def luma(im):
    return im @ np.array([0.2126, 0.7152, 0.0722])


def masks(idp):
    im = np.asarray(Image.open(HERE / idp).convert("RGB")).astype(int)
    R, G = im[..., 0], im[..., 1]
    m = {"front": (R > T_ID) & (G <= T_ID), "bevel": (R > T_ID) & (G > T_ID), "side": (R <= T_ID) & (G > T_ID)}
    m["letters"] = m["front"] | m["bevel"] | m["side"]
    m["env"] = ~ndimage.binary_dilation(m["letters"], iterations=2)
    glyph = np.zeros(R.shape, "U1")
    for g, v in GLYPH_R.items():
        glyph[(np.abs(R - v) <= 8) & m["front"]] = g
    return m, glyph


def save_mask(m, name):
    p = HERE / "qc" / f"{name}.png"
    Image.fromarray((m * 255).astype(np.uint8)).save(p)
    return p


def light_qc(frame, mask, out, gold=False):
    cmd = [sys.executable, str(LQC), str(HERE / frame), "--mask", str(mask), "--out", str(HERE / "qc" / out)]
    if gold:
        cmd.append("--gold")
    subprocess.run(cmd, check=False, capture_output=True, text=True)
    d = json.load(open(HERE / "qc" / f"{out}.json"))
    return {c["id"]: c["value"] for c in d["checks"]}, d.get("notes", d.get("raw"))


def stats(im, L, m):
    v = L[m]
    if v.size == 0:
        return None
    clip = (im[m] >= 0.98).any(-1).mean()
    return {"px": int(v.size), "median": float(np.median(v)), "p5": float(np.percentile(v, 5)),
            "p95": float(np.percentile(v, 95)), "clip_frac": float(clip),
            "median_rgb": [float(x) for x in np.median(im[m], 0)]}


def gradient_per_glyph(L, glyph):
    out = {}
    for g in GLYPH_R:
        ys, xs = np.nonzero(glyph == g)
        if len(ys) < 200:
            continue
        y0, y1 = ys.min(), ys.max()
        h = y1 - y0 + 1
        top = L[ys[ys <= y0 + 0.15 * h], xs[ys <= y0 + 0.15 * h]]
        bot = L[ys[ys >= y1 - 0.15 * h], xs[ys >= y1 - 0.15 * h]]
        out[g] = {"top": float(np.median(top)), "bottom": float(np.median(bot))}
    return out


def c_floor(im, L, m, glyph, front_med):
    rows = np.nonzero(m["letters"].any(1))[0]
    base = int(rows.max())
    cols = np.nonzero(m["letters"].any(0))[0]
    x0, x1 = cols.min(), cols.max()
    band = im[base + 4:base + 80, x0:x1 + 1]
    Lb = luma(band)
    tcols = np.nonzero((glyph == "T").any(0))[0]
    tb = im[base + 4:base + 120, tcols.min():tcols.max() + 1]
    red = tb[..., 0] - 0.5 * (tb[..., 1] + tb[..., 2])
    # seam: letter-free columns left and right of the word
    free = [c for c in list(range(20, max(21, x0 - 20))) + list(range(x1 + 20, im.shape[1] - 20))]
    prof = np.median(L[:, free], 1) if free else None
    seam = None
    if prof is not None:
        seg = prof[base - 12:base + 13]
        d = np.abs(np.diff(seg))
        seam = {"max_row_step": float(d.max()), "at_row": int(base - 12 + d.argmax()),
                "luma_base-10": float(prof[base - 10]), "luma_base+10": float(prof[base + 10]), "base_row": base,
                "columns": len(free)}
    return {"base_row": base, "reflection_mean_luma": float(Lb.mean()),
            "reflection_p99_luma": float(np.percentile(Lb, 99)),
            "reflection_over_front": float(Lb.mean() / front_med),
            "red_excess_under_T_p99.9": float(np.percentile(red, 99.9)),
            "red_excess_under_T_max": float(red.max()), "seam": seam}


def b_extra(im, L, m, glyph):
    vis = {g: int((glyph == g).sum()) for g in GLYPH_R}
    envcols = np.nonzero(~m["letters"].any(0))[0]
    hz = None
    if len(envcols) > 20:
        prof = np.median(L[:, envcols], 1)
        d = np.abs(np.diff(ndimage.uniform_filter1d(prof, 3)))
        hz = {"row": int(d.argmax()), "step": float(d.max()), "columns": int(len(envcols))}
    return {"front_px_per_glyph": vis, "horizon": hz}


def identity_rgba(idp, out):
    i = np.asarray(Image.open(HERE / idp).convert("RGB")).astype(float) / 255
    lin = np.where(i <= 0.04045, i / 12.92, ((i + 0.055) / 1.055) ** 2.4)
    R = lin[..., 0]
    lab, n = ndimage.label(R > 0.01)
    a = np.zeros_like(R)
    for k in range(1, n + 1):
        mm = lab == k
        if mm.sum() < 50:
            continue
        a[mm] = np.clip(R[mm] / np.percentile(R[mm], 99), 0, 1)
    rgba = np.zeros(R.shape + (4,), np.uint8)
    rgba[..., :3] = 255
    rgba[..., 3] = (a * 255).round()
    Image.fromarray(rgba, "RGBA").save(HERE / "qc" / out)
    return HERE / "qc" / out


def silhouette(idp, tag, target="qc/target_C_d0.6.png"):
    """Identity silhouette (front + bevel, R > 0 of the ID pass) vs the C2 master outlines projected through the SAME
    camera at bevel depth 0.6 m (project_target_hero.py on the frame's .blend)."""
    rgba = identity_rgba(idp, f"{tag}_identity_rgba.png")
    out = HERE / "qc" / f"sil_{tag}_d0.6"
    subprocess.run([sys.executable, str(SIL), str(HERE / target), str(rgba), "--ref-fg", "light",
                    "--out", str(out)], check=False, capture_output=True, text=True)
    d = json.load(open(str(out) + ".json"))
    return {c["id"]: c["value"] for c in d["checks"]}


def main():
    res = {}
    for comp, vers in FRAMES.items():
        for ver, (fr, idp) in vers.items():
            if not (HERE / fr).exists() or not (HERE / idp).exists():
                print("missing", comp, ver)
                continue
            tag = f"{ver}_{comp}"
            im = load(fr)
            L = luma(im)
            m, glyph = masks(idp)
            mp = {k: save_mask(m[k], f"{tag}_{k}_mask") for k in ("front", "bevel", "side", "letters")}
            lq, _ = light_qc(fr, mp["letters"], f"light_qc_{tag}")
            gq, gnotes = light_qc(fr, mp["bevel"], f"light_qc_{tag}_bevel_gold", gold=True)
            r = {"frame": fr, "id": idp, "shares": {k: float(m[k].mean()) for k in ("front", "bevel", "side")},
                 "light_qc_letters": lq, "light_qc_bevel": gq,
                 "front": stats(im, L, m["front"]), "bevel": stats(im, L, m["bevel"]), "side": stats(im, L, m["side"])}
            env = m["env"]
            r["env"] = {"mean_rgb": [float(x) for x in im[env].mean(0)], "median_luma": float(np.median(L[env])),
                        "blue_minus_red": float(im[env][:, 2].mean() - im[env][:, 0].mean()), "px": int(env.sum())}
            if r["front"] and r["side"]:
                r["sep_front_over_side"] = r["front"]["median"] / max(r["side"]["median"], 1e-4)
                r["sep_front_over_env"] = r["front"]["median"] / max(r["env"]["median_luma"], 1e-4)
            if comp == "C":
                r["gradient"] = gradient_per_glyph(L, glyph)
                r["floor"] = c_floor(im, L, m, glyph, r["front"]["median"])
                r["silhouette"] = silhouette(idp, tag, "qc/target_C_d0.6.png" if ver == "H02" else f"qc/target_H03_C_{V}_d0.6.png")
            if comp == "B":
                r.update(b_extra(im, L, m, glyph))
            res.setdefault(comp, {})[ver] = r
            print(comp, ver, "bevel clip %.4f" % gq.get("LIGHT-CLIP", -1), "front med %.3f" % r["front"]["median"])
    if (HERE / f"renders/{SM_C}_id/C_0001.png").exists():
        res.setdefault("geometry", {})["C_smooth_silhouette"] = silhouette(f"renders/{SM_C}_id/C_0001.png",
                                                                           "H03_C_smooth", f"qc/target_H03_C_{V}_d0.6.png")
        a = masks(f"renders/H03_C_{V}_id/C_0001.png")[0]
        b = masks(f"renders/{SM_C}_id/C_0001.png")[0]
        ia, ib = a["front"] | a["bevel"], b["front"] | b["bevel"]
        res["geometry"]["C_master_vs_smooth_identity_px"] = {
            "iou": float((ia & ib).sum() / (ia | ib).sum()), "differing_px": int((ia ^ ib).sum()),
            "master_px": int(ia.sum())}
        diff = np.zeros(ia.shape + (3,), np.uint8)
        diff[ia & ib] = (90, 90, 90)
        diff[ia & ~ib] = (255, 60, 60)
        diff[~ia & ib] = (60, 200, 255)
        Image.fromarray(diff).save(HERE / "qc/H03_C_master_vs_smooth_diff.png")
    if (HERE / f"renders/{SM_A}_id/A_0001.png").exists():
        a = masks(f"renders/H03_A_{V}_id/A_0001.png")[0]
        b = masks(f"renders/{SM_A}_id/A_0001.png")[0]
        ia, ib = a["front"] | a["bevel"], b["front"] | b["bevel"]
        res.setdefault("geometry", {})["A_master_vs_smooth_identity_px"] = {
            "iou": float((ia & ib).sum() / (ia | ib).sum()), "differing_px": int((ia ^ ib).sum())}
    res.setdefault("geometry", {})["smoothing_report"] = json.load(open(HERE / f"geometry/{SM_SET}/smoothing_report.json"))
    json.dump(res, open(HERE / "qc/H03_qc.json", "w"), indent=1)
    print("wrote qc/H03_qc.json")


if __name__ == "__main__":
    main()
