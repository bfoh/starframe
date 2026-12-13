"""H03 before/after sheets (Director's H02 revision order §9.4): one sheet per frame, H02 (left) vs H03 (right),
plus 3x detail crops of the regions the Director named, and the measured values from qc/H03_qc.json.

    python3 scripts/before_after_h03.py VERSION     (run from hero/; VERSION e.g. v2 -> renders/H03_{A,B,C}_v2)
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parents[1]
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
H02 = {"A": "renders/A_v2/A_0001.png", "B": "renders/B_v1/B_0001.png", "C": "renders/C_v3/C_0001.png"}
TITLE = {"A": "A - The Impossible Surface", "B": "B - The Monumental Discovery", "C": "C - The Hero Revelation"}
# detail crops (x0, y0, x1, y1 at 1280x720) of the regions the Director's notes name, chosen per version because A and
# B were reframed; shown at 2x. (label, H02 box, H03 box)
CROPS = {
    "A": [("gold bevel highlight (A1)", (120, 200, 440, 380), (780, 200, 1100, 380)),
          ("white face falloff (A2)", (540, 280, 860, 460), (620, 260, 940, 440))],
    "B": [("letters receding (B4)", (520, 240, 840, 420), (440, 180, 760, 360)),
          ("ground (B3)", (100, 500, 420, 680), (100, 520, 420, 700))],
    "C": [("base of the T and the floor (C2, C3)", (150, 380, 470, 560), (150, 380, 470, 560)),
          ("S bevel and front (C1, C4)", (690, 180, 1010, 360), (690, 180, 1010, 360))],
}


def font(sz, bold=False):
    return ImageFont.truetype(FONT, sz, index=1 if bold else 0)


def fmt(v, pct=False):
    if v is None:
        return "-"
    return f"{100 * v:.2f} %" if pct else f"{v:.3f}"


def rows_for(comp, q):
    o, n = q.get("H02", {}), q.get("H03", {})
    out = [("gold bevel clipping (light_qc)", fmt(_get(o, ("light_qc_bevel", "LIGHT-CLIP")), True),
            fmt(_get(n, ("light_qc_bevel", "LIGHT-CLIP")), True)),
           ("gold hue / saturation", _hs(o), _hs(n)),
           ("front median luma (p5-p95)", _fr(o), _fr(n)),
           ("sidewall median luma", fmt(_get(o, ("side", "median"))), fmt(_get(n, ("side", "median")))),
           ("environment mean RGB", _rgb(o), _rgb(n))]
    if comp == "C":
        out += [("front top / bottom (I)", _tb(o, "I"), _tb(n, "I")),
                ("floor reflection / front", fmt(_get(o, ("floor", "reflection_over_front"))),
                 fmt(_get(n, ("floor", "reflection_over_front")))),
                ("red excess under T (p99.9)", fmt(_get(o, ("floor", "red_excess_under_T_p99.9"))),
                 fmt(_get(n, ("floor", "red_excess_under_T_p99.9")))),
                ("base seam: max row step", fmt(_get(o, ("floor", "seam", "max_row_step"))),
                 fmt(_get(n, ("floor", "seam", "max_row_step")))),
                ("silhouette IoU vs C2 target", fmt(_get(o, ("silhouette", "SIL-IOU"))),
                 fmt(_get(n, ("silhouette", "SIL-IOU"))))]
    if comp == "B":
        out += [("visible front px T/I/P/S/Y", _vis(o), _vis(n))]
    return out


def _get(r, k):
    for x in k:
        if not isinstance(r, dict) or x not in r:
            return None
        r = r[x]
    return r


def _hs(r):
    h, s = _get(r, ("light_qc_bevel", "GOLD-HUE")), _get(r, ("light_qc_bevel", "GOLD-SAT"))
    return "-" if h is None else f"{h:.1f} deg / {s:.2f}"


def _fr(r):
    f = r.get("front") if r else None
    return "-" if not f else f"{f['median']:.3f} ({f['p5']:.2f}-{f['p95']:.2f})"


def _rgb(r):
    e = _get(r, ("env", "mean_rgb"))
    return "-" if e is None else "(" + ", ".join(f"{x:.2f}" for x in e) + ")"


def _tb(r, g):
    t = _get(r, ("gradient", g))
    return "-" if t is None else f"{t['top']:.3f} / {t['bottom']:.3f}"


def _vis(r):
    v = r.get("front_px_per_glyph") if r else None
    return "-" if not v else "/".join(str(v[k]) for k in "TIPSY")


def main():
    ver = sys.argv[1]
    q = json.load(open(HERE / "qc/H03_qc.json")) if (HERE / "qc/H03_qc.json").exists() else {}
    for comp in "ABC":
        a = Image.open(HERE / H02[comp]).convert("RGB")
        b = Image.open(HERE / f"renders/H03_{comp}_{ver}/{comp}_0001.png").convert("RGB")
        W = 1280 * 2 + 60
        rows = rows_for(comp, q.get(comp, {}))
        Hh = 120 + 720 + 40 + 44 * (len(rows) + 1) + 40 + 60 + 360 + 40
        s = Image.new("RGB", (W, Hh), (14, 16, 24))
        d = ImageDraw.Draw(s)
        d.text((20, 20), f"{TITLE[comp]}: before / after", fill=(235, 235, 240), font=font(40, True))
        d.text((20, 74), f"left: H02 ({H02[comp]})    right: H03 (renders/H03_{comp}_{ver})    same 1280x720, "
                         "no retouching", fill=(150, 155, 170), font=font(22))
        s.paste(a, (20, 120))
        s.paste(b, (20 + 1280 + 20, 120))
        y = 120 + 720 + 30
        d.text((20, y), "measured (qc/H03_qc.json)", fill=(235, 235, 240), font=font(26, True))
        d.text((900, y), "H02", fill=(235, 235, 240), font=font(26, True))
        d.text((1500, y), "H03", fill=(235, 235, 240), font=font(26, True))
        for k, (lab, o, n) in enumerate(rows):
            yy = y + 44 * (k + 1)
            d.text((20, yy), lab, fill=(190, 195, 210), font=font(24))
            d.text((900, yy), str(o), fill=(235, 235, 240), font=font(24))
            d.text((1500, yy), str(n), fill=(235, 235, 240), font=font(24))
        # detail crops: per Director note, H02 then H03 at 2x; the crop boxes are outlined on the full frames
        yc = y + 44 * (len(rows) + 1) + 40
        for k, (lab, ba, bb) in enumerate(CROPS[comp]):
            for j, (img, box, ox) in enumerate(((a, ba, 20), (b, bb, 20 + 1280 + 20))):
                d.rectangle([ox + box[0], 120 + box[1], ox + box[2], 120 + box[3]], outline=(255, 200, 60), width=2)
                d.text((ox + box[0] + 4, 120 + box[1] + 2), str(k + 1), fill=(255, 200, 60), font=font(20, True))
                x = 20 + k * 1300 + j * 650
                s.paste(img.crop(box).resize((640, 360), Image.LANCZOS), (x, yc + 40))
                d.text((x, yc + 6), f"{k + 1}. {lab}: {'H02' if j == 0 else 'H03'}", fill=(190, 195, 210),
                       font=font(22))
        s.save(HERE / f"review/H03_before_after_{comp}.png")
        print("wrote", f"review/H03_before_after_{comp}.png")


def a3_sheet(ver):
    """A3: the master geometry vs the P/S smoothing PROPOSAL C2_smooth_v2, same world and camera (frame A)."""
    import numpy as np
    m = Image.open(HERE / f"renders/H03_A_{ver}/A_0001.png").convert("RGB")
    sm = Image.open(HERE / f"renders/H03_A_{ver}_geomS2/A_0001.png").convert("RGB")
    rep = json.load(open(HERE / "geometry/C2_smooth_v2/smoothing_report.json"))
    q = json.load(open(HERE / "qc/H03_qc.json")) if (HERE / "qc/H03_qc.json").exists() else {}
    geo = q.get("geometry", {})
    W, Hh = 2620, 120 + 720 + 40 + 400 + 40 + 44 * 9 + 40
    s = Image.new("RGB", (W, Hh), (14, 16, 24))
    d = ImageDraw.Draw(s)
    d.text((20, 20), "A3 - smoothed S/P geometry: a PROPOSAL, not the master", fill=(235, 235, 240), font=font(40, True))
    d.text((20, 74), f"left: master C2 geometry (renders/H03_A_{ver})    right: proposal C2_smooth_v2 "
                     f"(renders/H03_A_{ver}_geomS2)    same world, camera and light; needs the Director's approval",
           fill=(150, 155, 170), font=font(22))
    s.paste(m, (20, 120))
    s.paste(sm, (1320, 120))
    box = (700, 150, 1020, 330)
    y = 120 + 720 + 30
    for j, (img, ox) in enumerate(((m, 20), (sm, 1320))):
        d.rectangle([ox + box[0], 120 + box[1], ox + box[2], 120 + box[3]], outline=(255, 200, 60), width=2)
        s.paste(img.crop(box).resize((640, 360), Image.LANCZOS), (20 + j * 650, y + 40))
        d.text((20 + j * 650, y + 6), "S bevel, 2x: " + ("master" if j == 0 else "proposal"), fill=(190, 195, 210),
               font=font(22))
    ida, idb = HERE / f"renders/H03_C_{ver}_id/C_0001.png", HERE / f"renders/H03_C_{ver}_geomS2_id/C_0001.png"
    if ida.exists() and idb.exists():
        # frame C identity (R > 30 of the ID pass), P and S region at 2x: grey = both, cyan = only the master,
        # orange = only the proposal (1-px changes are dilated by 1 px so they can be seen at this size)
        from scipy import ndimage
        ma = np.asarray(Image.open(ida).convert("RGB"))[..., 0] > 30
        mb = np.asarray(Image.open(idb).convert("RGB"))[..., 0] > 30
        v = np.zeros(ma.shape + (3,), np.uint8)
        v[ma & mb] = (90, 90, 95)
        v[ndimage.binary_dilation(ma & ~mb)] = (60, 200, 255)
        v[ndimage.binary_dilation(mb & ~ma)] = (255, 150, 40)
        box2 = (460, 180, 920, 440)
        s.paste(Image.fromarray(v).crop(box2).resize((640, 362), Image.NEAREST), (1320, y + 40))
        d.text((1320, y + 6), f"frame C identity, P and S at 1.4x: cyan = master only, orange = proposal only "
                              f"({int((ma ^ mb).sum())} px)", fill=(190, 195, 210), font=font(20))
    yy = y + 40 + 360 + 30
    rows = []
    for g in ("P", "S"):
        gg = rep["glyphs"][g]
        for o in gg["outlines"]:
            dm = o["deviation_m_at_H20"]
            rows.append(f"{g} outline {o['poly']}: max shift {1000 * dm['max_m']:.0f} mm, p95 {1000 * dm['p95_m']:.0f} mm "
                        f"(20 m letters); curvature noise rms {o['hf_curvature_noise_deg_rms'][0]:.2f} -> "
                        f"{o['hf_curvature_noise_deg_rms'][1]:.2f} deg; bevel inset crossings "
                        f"{o['bevel_inset_crossings'][0]}/{o['bevel_inset_crossings'][1]}")
        rows.append(f"{g} filled area IoU vs master {gg['filled_iou_4000px_per_H']:.5f}, area change "
                    f"{gg['area_change_pct']:+.3f} %")
    for k, lab in (("C_master_vs_smooth_identity_px", "frame C"), ("A_master_vs_smooth_identity_px", "frame A")):
        if k in geo:
            rows.append(f"{lab}: rendered identity IoU master vs proposal {geo[k]['iou']:.5f} "
                        f"({geo[k]['differing_px']} px differ)")
    if "C_smooth_silhouette" in geo:
        rows.append(f"frame C proposal vs the approved C2 silhouette target: IoU {geo['C_smooth_silhouette']['SIL-IOU']:.5f}")
    d.text((20, yy), "measured (geometry/C2_smooth_v2/smoothing_report.json, qc/H03_qc.json)", fill=(235, 235, 240),
           font=font(26, True))
    for k, r in enumerate(rows):
        d.text((20, yy + 44 * (k + 1)), r, fill=(190, 195, 210), font=font(23))
    s.save(HERE / "review/H03_A3_geometry_proposal.png")
    print("wrote review/H03_A3_geometry_proposal.png")


if __name__ == "__main__":
    main()
    if (HERE / f"renders/H03_A_{sys.argv[1]}_geomS2/A_0001.png").exists():
        a3_sheet(sys.argv[1])
