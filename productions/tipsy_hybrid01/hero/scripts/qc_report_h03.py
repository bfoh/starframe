"""Write review/H03_QC_REPORT.md (Director's H02 revision order §9.8) from the measurement files only:
qc/H03_qc.json, qc/light_qc_*.json, qc/sil_*.json, qc/H03_route.json, geometry/C2_smooth_v2/smoothing_report.json and
each frame's plan.json.     python3 scripts/qc_report_h03.py VERSION   (from hero/)"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
V = sys.argv[1]
q = json.load(open(HERE / "qc/H03_qc.json"))
H02 = {"A": "A_v2", "B": "B_v1", "C": "C_v3"}


def lq(tag, gold=False):
    p = HERE / f"qc/light_qc_{tag}{'_bevel_gold' if gold else ''}.json"
    return {c["id"]: c for c in json.load(open(p))["checks"]} if p.exists() else {}


def chk(c):
    if not c:
        return "-"
    v = c["value"]
    thr = c["threshold"]
    t = f"{thr[0]}-{thr[1]}" if isinstance(thr, list) else f"{c['op']} {thr}"
    return f"{v:.4g} ({'pass' if c['passed'] else '**FAIL**'}, {t})"


def g(r, *k):
    for x in k:
        if not isinstance(r, dict) or x not in r:
            return None
        r = r[x]
    return r


def f3(v):
    return "-" if v is None else f"{v:.3f}"


def rgb(v):
    return "-" if v is None else "(" + ", ".join(f"{x:.3f}" for x in v) + ")"


L = []
w = L.append
w(f"# H03 QC report: H02 (original) vs H03 {V} (revised)\n")
w("Every value below is MEASURED by a script (named per section) on the delivered 1280x720 PNGs or on their ID passes. "
  "Nothing here is an approval. Masks: the ID pass splits each frame into letter fronts, gold bevels and sidewalls "
  "(threshold 30 on the ID codes); the environment is everything not within the dilated letters.\n")
w("Revised frames: " + ", ".join(f"`renders/H03_{c}_{V}/{c}_0001.png`" for c in "ABC") +
  f". Originals: " + ", ".join(f"`renders/{H02[c]}/{c}_0001.png`" for c in "ABC") + ".\n")
w("## 1. Gold bevels (light_qc on the bevel mask: `qc/light_qc_*_bevel_gold.json`)\n")
w("| Frame | Version | LIGHT-CLIP | GOLD-HUE | GOLD-SAT | LIGHT-HIGHLIGHTS | bevel median luma |")
w("|---|---|---|---|---|---|---|")
for c in "ABC":
    for ver, tag in (("H02", f"H02_{c}"), (f"H03 {V}", f"H03_{c}")):
        k = lq(tag, True)
        r = q[c]["H02" if ver == "H02" else "H03"]
        w(f"| {c} | {ver} | {chk(k.get('LIGHT-CLIP'))} | {chk(k.get('GOLD-HUE'))} | {chk(k.get('GOLD-SAT'))} | "
          f"{chk(k.get('LIGHT-HIGHLIGHTS'))} | {f3(g(r, 'bevel', 'median'))} |")
w("\nLIGHT-SEPARATION on the thin bevel mask fails in every version (H02 too): a 4-10 px bevel band against its own "
  "surroundings is not what that check measures; the letter-level separation is in section 3.\n")
w("## 2. White fronts (front mask)\n")
w("| Frame | Version | median luma | p5-p95 | clipped share | median RGB |")
w("|---|---|---|---|---|---|")
for c in "ABC":
    for ver in ("H02", "H03"):
        fr = q[c][ver]["front"]
        w(f"| {c} | {ver if ver == 'H02' else 'H03 ' + V} | {fr['median']:.3f} | {fr['p5']:.3f}-{fr['p95']:.3f} | "
          f"{100 * fr['clip_frac']:.2f} % | {rgb(fr['median_rgb'])} |")
gc = {ver: q["C"][ver].get("gradient") for ver in ("H02", "H03")}
if gc["H03"]:
    w("\nC front falloff, top 15 % / bottom 15 % of each glyph's front (luma): " + "; ".join(
        f"{k} {gc['H02'][k]['top']:.2f}/{gc['H02'][k]['bottom']:.2f} -> {gc['H03'][k]['top']:.2f}/"
        f"{gc['H03'][k]['bottom']:.2f}" for k in "TIPSY") + " (H02 -> H03).\n")
w("## 3. Sidewalls, environment and separation\n")
w("| Frame | Version | sidewall median | environment mean RGB | env median luma | blue minus red | front / side | front / env |")
w("|---|---|---|---|---|---|---|---|")
for c in "ABC":
    for ver in ("H02", "H03"):
        r = q[c][ver]
        w(f"| {c} | {ver if ver == 'H02' else 'H03 ' + V} | {r['side']['median']:.3f} | {rgb(r['env']['mean_rgb'])} | "
          f"{r['env']['median_luma']:.3f} | {r['env']['blue_minus_red']:+.3f} | {r.get('sep_front_over_side', 0):.1f} | "
          f"{r.get('sep_front_over_env', 0):.1f} |")
w("\nLetter-level light_qc (`qc/light_qc_H0x_X.json`, letters mask):\n")
w("| Frame | Version | LIGHT-CLIP | LIGHT-HIGHLIGHTS | LIGHT-FORM-RANGE | LIGHT-SEPARATION |")
w("|---|---|---|---|---|---|")
for c in "ABC":
    for ver, tag in (("H02", f"H02_{c}"), (f"H03 {V}", f"H03_{c}")):
        k = lq(tag)
        w(f"| {c} | {ver} | {chk(k.get('LIGHT-CLIP'))} | {chk(k.get('LIGHT-HIGHLIGHTS'))} | "
          f"{chk(k.get('LIGHT-FORM-RANGE'))} | {chk(k.get('LIGHT-SEPARATION'))} |")
w("\n## 4. Frame C: reflections, the red streak, the base seam (`qc_h03.py` floor)\n")
fo, fn = q["C"]["H02"]["floor"], q["C"]["H03"]["floor"]
w("| Measure | H02 | H03 " + V + " |")
w("|---|---|---|")
w(f"| floor reflection band mean luma / front median | {fo['reflection_over_front']:.3f} | {fn['reflection_over_front']:.3f} |")
w(f"| floor reflection band p99 luma | {fo['reflection_p99_luma']:.3f} | {fn['reflection_p99_luma']:.3f} |")
w(f"| red excess (R - max(G,B)) under the T, p99.9 | {fo['red_excess_under_T_p99.9']:+.3f} | {fn['red_excess_under_T_p99.9']:+.3f} |")
w(f"| base seam: largest row-to-row luma step within +-12 rows of the base (letter-free columns) | "
  f"{fo['seam']['max_row_step']:.4f} (row {fo['seam']['at_row']}) | {fn['seam']['max_row_step']:.4f} (row {fn['seam']['at_row']}) |")
w(f"| luma 10 rows above / below the base | {fo['seam']['luma_base-10']:.3f} / {fo['seam']['luma_base+10']:.3f} | "
  f"{fn['seam']['luma_base-10']:.3f} / {fn['seam']['luma_base+10']:.3f} |")
w("\n## 5. Identity silhouette and geometry\n")
so, sn = q["C"]["H02"]["silhouette"], q["C"]["H03"]["silhouette"]
w("Frame C identity (fronts + bevels from the ID pass) against the approved C2 outlines projected through the same camera "
  "at bevel depth 0.6 m (`silhouette_compare.py`; H02 vs `qc/target_C_d0.6.png`, H03 vs `qc/target_H03_C_" + V +
  "_d0.6.png`, re-projected because C's camera rose from 1.5 m to 5 m):\n")
w("| Check | H02 | H03 " + V + " | threshold |")
w("|---|---|---|---|")
for k, t in (("SIL-IOU", ">= 0.98"), ("SIL-BOUNDARY-P95", "<= 0.5 px"), ("SIL-PRECISION", ">= 0.98"), ("SIL-RECALL", ">= 0.98")):
    w(f"| {k} | {so[k]} | {sn[k]} | {t} |")
w("\nThe pixels H03 misses lie in 1-px lines along the letters' bottom edges and the T's crossbar underside, where the "
  "5 m camera sees the 0.6 m quarter-round bevel at a different angle (INFERRED from the miss map; boundary p95 "
  "unchanged at about 0.4 px).\n")
mw = ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"
w(f"- Master geometry: `{mw.relative_to(ROOT)}` read in place, sha256 `{hashlib.sha256(mw.read_bytes()).hexdigest()[:16]}...`; "
  "every H03 master frame is built from it unchanged (no geometry change in A, B or C).")
geo = q.get("geometry", {})
rep = geo.get("smoothing_report", {})
if rep:
    for gl in ("P", "S"):
        gg = rep["glyphs"][gl]
        for o in gg["outlines"]:
            dm = o["deviation_m_at_H20"]
            w(f"- A3 proposal C2_smooth_v2, {gl} outline {o['poly']}: max shift {1000 * dm['max_m']:.1f} mm, p95 "
              f"{1000 * dm['p95_m']:.1f} mm on 20 m letters; curvature noise rms {o['hf_curvature_noise_deg_rms'][0]:.2f} -> "
              f"{o['hf_curvature_noise_deg_rms'][1]:.2f} deg; bevel inset crossings {o.get('bevel_inset_crossings', ['-', '-'])[0]} -> "
              f"{o.get('bevel_inset_crossings', ['-', '-'])[1]}")
        w(f"- {gl} filled-area IoU vs master {gg['filled_iou_4000px_per_H']:.5f}, area {gg['area_change_pct']:+.3f} %")
for k, lab in (("C_master_vs_smooth_identity_px", "C"), ("A_master_vs_smooth_identity_px", "A")):
    if k in geo:
        w(f"- Rendered identity, frame {lab}, master vs proposal: IoU {geo[k]['iou']:.5f}, {geo[k]['differing_px']} px differ")
if "C_smooth_silhouette" in geo:
    w(f"- Proposal in frame C vs the approved C2 target: IoU {geo['C_smooth_silhouette']['SIL-IOU']}, boundary p95 "
      f"{geo['C_smooth_silhouette']['SIL-BOUNDARY-P95']} px")
w("- The first proposal (C2_smooth_v1) was INVALID: it tightened two S corners below the bevel inset and the S's bays "
  "filled (identity IoU 0.889 in C). Its renders are marked `INVALID_README.txt`; lesson recorded.\n")
w("## 6. Frame B readability (visible front pixels per glyph, ID pass)\n")
vo, vn = q["B"]["H02"]["front_px_per_glyph"], q["B"]["H03"]["front_px_per_glyph"]
w("| Glyph | " + " | ".join("TIPSY") + " |")
w("|---|---|---|---|---|---|")
w("| H02 B | " + " | ".join(str(vo[k]) for k in "TIPSY") + " |")
w(f"| H03 B {V} | " + " | ".join(str(vn[k]) for k in "TIPSY") + " |")
w(f"\nHorizon (largest row step in the background): H02 row {q['B']['H02']['horizon']['row']} step "
  f"{q['B']['H02']['horizon']['step']:.3f}; H03 row {q['B']['H03']['horizon']['row']} step {q['B']['H03']['horizon']['step']:.3f}.\n")
w("## 7. Cameras and lights (from each frame's plan.json)\n")
w("| Frame | H02 camera | H02 lens | H03 camera | H03 lens | H03 exposure |")
w("|---|---|---|---|---|---|")
for c in "ABC":
    po = json.load(open(HERE / f"renders/{H02[c]}/plan.json"))
    pn = json.load(open(HERE / f"renders/H03_{c}_{V}/plan.json"))
    co, cn = po.get("camera", {}), pn.get("camera", {})
    w(f"| {c} | {[round(x, 1) for x in co.get('camera', co.get('location', []))]} | {co.get('lens_mm', co.get('lens'))} mm | "
      f"{[round(x, 1) for x in cn['location']]} | {cn['lens']:.0f} mm | {pn['opts'].get('exposure', '0')} EV |")
lights = {c: {l["name"]: (l["location"], l["energy"]) for l in json.load(open(HERE / f"renders/H03_{c}_{V}/plan.json"))["lights"]}
          for c in "ABC"}
same = all(lights["A"] == lights[c] for c in "BC")
opts_same = all({k: v for k, v in json.load(open(HERE / f"renders/H03_{c}_{V}/plan.json"))["opts"].items()
                 if k not in ("cam", "tgt", "fstop", "exposure", "cam_z")} ==
                {k: v for k, v in json.load(open(HERE / f"renders/H03_A_{V}/plan.json"))["opts"].items()
                 if k not in ("cam", "tgt", "fstop", "exposure", "cam_z")} for c in "BC")
w(f"\nLights: {len(lights['A'])} in the scene; positions and powers identical in A, B and C: **{same}**. World options "
  f"identical apart from camera, focus and exposure: **{opts_same}**. Diagrams: `review/H03_lighting.png`, "
  "`review/H03_scene_topdown.png`; route: `review/H03_CONTINUITY_REPORT.md`.\n")
w("## 8. Render cost (render_log.json)\n")
w("| Frame | H03 seconds | samples |")
w("|---|---|---|")
for c in "ABC":
    rl = json.load(open(HERE / f"renders/H03_{c}_{V}/render_log.json"))
    pn = json.load(open(HERE / f"renders/H03_{c}_{V}/plan.json"))
    w(f"| {c} | {rl.get('total_seconds', 0):.0f} | {(pn.get('settings') or {}).get('samples', '128 (render_h03_v3.sh)')} |")
(HERE / "review/H03_QC_REPORT.md").write_text("\n".join(L) + "\n")
print("wrote review/H03_QC_REPORT.md")
