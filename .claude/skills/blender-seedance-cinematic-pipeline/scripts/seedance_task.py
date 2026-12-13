#!/usr/bin/env python3
"""Prepare (never submit) a Seedance generation task from a SHOT SPEC and an approved REFERENCE KIT.

    python3 seedance_task.py --spec SHOT_SPEC.json --kit KIT_DIR --out TASK_DIR [--video-url URL]

Writes TASK_DIR/task_plan.json (one validated argument set per mode, the exact dict a later
seedance_create_video call would receive) and TASK_DIR/SEEDANCE_TASK.md (prompt, which reference does what,
protected elements, authorised enhancements, forbidden distortions, cost per mode, approval checkpoint).

Modes, in the Director's order of preference ("Prefer video-guided generation or controlled video editing"):
  B1 edit      omni_reference_task_type=edit on the Blender guide video (+ hero image): keeps the guide's length and
               aspect; the prompt must say what to replace/add. Needs the guide at a public https URL or asset:// ID.
  B2 vref      reference-to-video: guide video as @Video 1 for camera motion, hero as @Image 1 for appearance.
               Same hosting requirement.
  B3 frames    first_frame = opening, last_frame = ending (local images are inlined: no hosting). The camera move
               exists only as words; weakest motion control.
Nothing here calls BytePlus. Submission needs the Director's recorded authorisation (tools/authorize_paid.py) and
the guard hook still asks before each call.
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hybrid_io as io  # noqa: E402
import seedance_caps as caps  # noqa: E402

REQUIRED = ("shot", "purpose", "duration_s", "unchanged", "authorized_enhancements", "lighting_atmosphere",
            "physical_movement", "start_composition", "end_composition", "forbidden")


def bullet(xs):
    return "; ".join(xs)


def prompt_for(mode, s):
    # every free-text field ends with exactly one full stop, wherever the template places it
    s = {k: (v.strip().rstrip(".") + "." if isinstance(v, str) and k != "shot" else v) for k, v in s.items()}
    keep = bullet(s["unchanged"])
    allow = bullet(s["authorized_enhancements"])
    forbid = bullet(s["forbidden"])
    timing = f"{s['duration_s']} seconds, one continuous shot, no cuts."
    if mode == "B1":
        return (f"Edit @Video 1. Replace its plain preview surfaces and empty sky with a finished cinematic look: {allow}. "
                f"Use @Image 1 only as the look reference for light and material. "
                f"Keep exactly as in @Video 1: {keep}. Keep the camera path, framing, timing and every object's position "
                f"identical to @Video 1, frame for frame. Lighting and atmosphere: {s['lighting_atmosphere']} "
                f"Motion: {s['physical_movement']} Do not: {forbid}.")
    if mode == "B2":
        return (f"{s['purpose']} Follow the camera movement of @Video 1 exactly: same path, speed, framing and timing. "
                f"@Image 1 shows the intended appearance. {timing} Start: {s['start_composition']} "
                f"End: {s['end_composition']} Keep unchanged: {keep}. You may enhance: {allow}. "
                f"Lighting and atmosphere: {s['lighting_atmosphere']} Motion: {s['physical_movement']} Do not: {forbid}.")
    return (f"{s['purpose']} {timing} The video starts exactly on the first frame image and ends exactly on the last "
            f"frame image. Camera: {s['physical_movement']} Start: {s['start_composition']} End: {s['end_composition']} "
            f"Keep unchanged: {keep}. You may enhance: {allow}. Lighting and atmosphere: {s['lighting_atmosphere']} "
            f"Do not: {forbid}.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--video-url", default=None, help="public https:// or asset:// location of 04_camera_guide.mp4 "
                    "(only after the Director decides how client material may be hosted)")
    a = ap.parse_args(argv)
    s = io.read_json(a.spec)
    miss = [k for k in REQUIRED if k not in s]
    if miss:
        sys.exit(f"shot spec misses {miss}")
    kit = pathlib.Path(a.kit).resolve()
    man = io.read_json(kit / "manifest.json")
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    res, ratio = s.get("resolution", "720p"), s.get("ratio", "16:9")
    W, H = man["size"]
    d = float(s["duration_s"])
    guide = man["files"]["04_camera_guide.mp4"]
    video = a.video_url or str(kit / "04_camera_guide.mp4")
    media = {video: {"kind": "video", "width": W, "height": H, "fps": guide["fps"], "seconds": guide["frames"] / guide["fps"],
                     "mb": guide["mb"], "local": not video.startswith(("https://", "asset://"))}}
    for k in ("01_opening.png", "02_ending.png", "03_hero.png", "07_identity_reference.png"):
        f = man["files"][k]
        media[str(kit / k)] = {"kind": "image", "width": f["size"][0], "height": f["size"][1], "mb": f["mb"]}
    common = {"resolution": res, "generate_audio": False, "watermark": False, "return_last_frame": True}
    modes = {
        "B1": dict(common, prompt=prompt_for("B1", s), video_references=[video], image_references=[str(kit / "03_hero.png")],
                   omni_reference_task_type="edit", ratio="adaptive", duration=-1),
        "B2": dict(common, prompt=prompt_for("B2", s), video_references=[video], image_references=[str(kit / "03_hero.png")],
                   ratio=ratio, duration=int(round(d))),
        "B3": dict(common, prompt=prompt_for("B3", s), first_frame=str(kit / "01_opening.png"),
                   last_frame=str(kit / "02_ending.png"), ratio="adaptive", duration=int(round(d))),
    }
    gs = guide["frames"] / guide["fps"]
    cost = {"B1": caps.estimate(res, ratio, gs, video_input_s=gs), "B2": caps.estimate(res, ratio, int(round(d)), video_input_s=gs),
            "B3": caps.estimate(res, ratio, int(round(d)))}
    plan = {"shot": s["shot"], "kit": str(kit), "kit_status": man["status"], "model": s.get("model", caps.MODEL_DEFAULT),
            "submitted": False, "modes": {}}
    for m, t in modes.items():
        errs, warns = caps.validate(t, media)
        t["model"] = plan["model"]
        plan["modes"][m] = {"arguments": t, "errors": errs, "warnings": warns, "cost": cost[m],
                            "ready": not errs and man["status"].startswith("APPROVED")}
    plan["recommended"] = s.get("recommended_mode", "B1")
    io.write_json(out / "task_plan.json", plan)
    md = [f"# Seedance task plan: {s['shot']}", "",
          "**Not submitted. No paid generation is authorised.** Each mode below is the exact argument set a later "
          "`seedance_create_video` call would receive, checked against our connection (`seedance_caps.py`).", "",
          f"- Kit: `{kit}` ({man['status']})", f"- Model: `{plan['model']}` (our connection's default)",
          f"- Recommended mode: **{plan['recommended']}**", "",
          "## Shot", f"- Purpose: {s['purpose']}", f"- Duration: {s['duration_s']} s at 24 fps ({res}, {ratio})",
          f"- Start composition: {s['start_composition']}", f"- End composition: {s['end_composition']}",
          f"- Lighting and atmosphere: {s['lighting_atmosphere']}", f"- Physical movement: {s['physical_movement']}", "",
          "## Which reference does what",
          "- `04_camera_guide.mp4` (@Video 1, B1/B2): camera path, framing, timing, object positions.",
          "- `03_hero.png` (@Image 1, B1/B2): intended light and material appearance.",
          "- `01_opening.png` / `02_ending.png` (B3): exact first and last frames.",
          "- `07_identity_reference.png`: NOT sent. Brand geometry is never given to the model to redraw; it is restored "
          "afterwards by compositing the exact Blender render (Phase 7).", "",
          "## Must remain unchanged", *[f"- {x}" for x in s["unchanged"]], "",
          "## Seedance may enhance", *[f"- {x}" for x in s["authorized_enhancements"]], "",
          "## Forbidden distortions", *[f"- {x}" for x in s["forbidden"]], "",
          "## Modes, validation and cost", "",
          "| Mode | Input shape | Errors | Warnings | Tokens | USD (estimate) |", "|---|---|---|---|---|---|"]
    shape = {"B1": "edit guide video + hero image", "B2": "reference video + hero image", "B3": "first + last frame"}
    for m, v in plan["modes"].items():
        md.append(f"| {m} | {shape[m]} | {len(v['errors'])} | {len(v['warnings'])} | {v['cost']['tokens']:,} | {v['cost']['usd']:.2f} |")
    md += ["", "Cost basis: tokens = W x H x (24 x seconds + 1) / 1024 (MEASURED on this account's own task records); "
           "USD rates are UNVERIFIED third-party figures (see docs/SEEDANCE_CAPABILITY_REPORT.md). Confirm on the BytePlus bill.", ""]
    for m, v in plan["modes"].items():
        md += [f"### {m}: {shape[m]}", "", "Prompt:", "", "> " + v["arguments"]["prompt"], ""]
        md += [f"- ERROR: {e}" for e in v["errors"]] + [f"- warning: {w}" for w in v["warnings"]] + [""]
    md += ["## Director approval checkpoint", "",
           "Submission needs, in the Director's own words: the mode, the maximum spend, how (and whether) the guide "
           "video may be hosted for B1/B2, and approval of the kit. Then: "
           "`python3 tools/authorize_paid.py add --tool mcp__byteplus-seedance__seedance_create_video --quote \"...\" --source \"...\"`.",
           "One task at a time; no automatic retries or batches."]
    (out / "SEEDANCE_TASK.md").write_text("\n".join(md) + "\n")
    for m, v in plan["modes"].items():
        print(m, "errors", len(v["errors"]), "warnings", len(v["warnings"]), "usd", v["cost"]["usd"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
