"""Critic (render 2) I-3: "the blades do not fade before they reach the lens". For each of the 72 ring blades, the view
depth at which it leaves the frame (no corner inside the 30 mm frame, camera on the travel axis through P), and the
near-fade factor it has there (FADE_NEAR 0.12 -> FADE_FAR 0.60 m, smoothstep, as the material does).

    python3 qc/checks/blade_exit_depth.py     (run in stages/blocking/B_v04) -> qc/checks/blade_exit_depth.json
"""
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parents[2]
L = json.loads((HERE / "blocking_log.json").read_text())
cx, cz = L["P"][0], L["P"][2]
hx, hz = 18.0 / 30.0, 7.5 / 30.0
NEAR, FAR = 0.12, 0.60


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


out = []
for r in L["sheets"]:
    xs = [q[0] - cx for q in r["corners_xz"]]
    zs = [q[1] - cz for q in r["corners_xz"]]
    cand = []                      # the depth at which the blade is wholly beyond one edge of the frame
    if min(xs) > 0:
        cand.append(min(xs) / hx)
    if max(xs) < 0:
        cand.append(-max(xs) / hx)
    if min(zs) > 0:
        cand.append(min(zs) / hz)
    if max(zs) < 0:
        cand.append(-max(zs) / hz)
    d = max(cand) if cand else None
    out.append({"y_rel": r["y_rel"], "exit_depth_m": None if d is None else round(d, 3),
                "fade_at_exit": None if d is None else round(smooth((d - NEAR) / (FAR - NEAR)), 3)})
ds = sorted(o["exit_depth_m"] for o in out if o["exit_depth_m"] is not None)
fa = [o["fade_at_exit"] for o in out if o["fade_at_exit"] is not None]
summary = {"blades": len(out), "never_wholly_beyond_one_edge": sum(o["exit_depth_m"] is None for o in out),
           "exit_depth_m_min_median_max": [ds[0], ds[len(ds) // 2], ds[-1]],
           "share_leaving_the_frame_beyond_FADE_FAR": round(sum(d > FAR for d in ds) / len(ds), 3),
           "fade_factor_at_exit_min_median": [min(fa), sorted(fa)[len(fa) // 2]]}
print(summary)
(HERE / "qc" / "checks" / "blade_exit_depth.json").write_text(json.dumps({"summary": summary, "blades": out}, indent=1))
