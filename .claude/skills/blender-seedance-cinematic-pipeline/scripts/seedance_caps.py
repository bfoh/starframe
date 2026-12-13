"""What OUR Seedance connection accepts (audited 22 Nov 2026), the measured token formula, cost estimates and a
payload validator. Data, not a client: nothing here calls BytePlus.

Evidence labels: MEASURED = from this account's own task records (seedance_list_tasks, 22 Nov 2026);
CONNECTION = enforced by the local MCP server ~/mcp-servers/byteplus-seedance-mcp (capabilities.py, server.py);
DOCUMENTED = docs.byteplus.com/docs/en/modelark/seedance-2-5.md (read 22 Nov 2026);
UNVERIFIED = third-party pages only (cometapi.com, seedance2.so), not BytePlus. The full report is
docs/SEEDANCE_CAPABILITY_REPORT.md.
"""
import math

MODEL_DEFAULT = "dreamina-seedance-2-5-260628"          # CONNECTION (.env SEEDANCE_MODEL_ID) + MEASURED (12 tasks)
FPS_OUT = 24                                              # MEASURED on all 12 tasks

# DOCUMENTED output sizes (W, H) for Seedance 2.5; the connection restricts resolution to 480p/720p/1080p
SIZES = {
    "480p": {"16:9": (854, 480), "4:3": (752, 560), "1:1": (640, 640), "3:4": (560, 752), "9:16": (480, 854), "21:9": (992, 432)},
    "720p": {"16:9": (1280, 720), "4:3": (1112, 834), "1:1": (960, 960), "3:4": (834, 1112), "9:16": (720, 1280), "21:9": (1470, 630)},
    "1080p": {"16:9": (1920, 1080), "4:3": (1664, 1248), "1:1": (1440, 1440), "3:4": (1248, 1664), "9:16": (1080, 1920), "21:9": (2206, 946)},
}

CONNECTION = {
    "resolutions": ("480p", "720p", "1080p"),            # docs also list 4k; the server rejects it for 2.5
    "ratios": ("16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"),
    "duration": (4, 30), "auto_duration": -1,
    "max_ref_images": 30, "max_ref_videos": 10, "max_ref_audios": 10, "max_ref_media_s": 30,
    "ref_video_clip_s": (2, 30), "edit_video_clip_s": (4, 30),
    "ref_video_fps": (24, 60), "ref_video_min_pixels": 614 * 664, "ref_video_max_pixels": 4096 * 2160,
    "image_side_px": (300, 6000), "image_aspect": (0.4, 2.5), "image_max_mb": 30, "video_max_mb": 200,
    "request_max_mb": 64,
    "local_video_upload": False,                          # CONNECTION + DOCUMENTED: URL or asset:// only
    "seed": False, "camera_fixed": False, "frames": False,
    "draft_mode": False,                                  # DOCUMENTED for 2.5, NOT exposed by our MCP server
    "output_url_hours": 24, "output_url_max_downloads": 100, "task_record_days": 7,
}

# UNVERIFIED (third-party, not on any BytePlus page we could read): USD per 1M tokens
RATE_NO_VIDEO_INPUT = 10.70
RATE_WITH_VIDEO_INPUT = 6.40


def out_size(resolution, ratio):
    if ratio == "adaptive":
        ratio = "16:9"
    return SIZES[resolution][ratio]


def tokens(width, height, seconds, fps=FPS_OUT):
    """MEASURED: tokens = W * H * (fps * seconds + 1) / 1024. Reproduces all six distinct records of this account
    exactly (1920x1080 4/5/6/8 s, 1112x834 4 s) and the server README's 854x480 4 s baseline."""
    return width * height * (fps * seconds + 1) / 1024.0


def estimate(resolution="720p", ratio="16:9", seconds=5, video_input_s=0.0, rate_no_video=RATE_NO_VIDEO_INPUT,
             rate_video=RATE_WITH_VIDEO_INPUT):
    """Cost estimate in USD. With a reference/edit video the input seconds are ASSUMED to be billed like output
    seconds at the lower rate (UNVERIFIED third-party description); confirm on the BytePlus bill."""
    w, h = out_size(resolution, ratio)
    t_out = tokens(w, h, seconds)
    if video_input_s:
        t_in = tokens(w, h, video_input_s)
        t = t_out + t_in
        usd = t / 1e6 * rate_video
        basis = f"({w}x{h}x({FPS_OUT}x{seconds}+1) + {w}x{h}x({FPS_OUT}x{video_input_s}+1))/1024 tokens x ${rate_video}/M (UNVERIFIED rate and input billing)"
    else:
        t = t_out
        usd = t / 1e6 * rate_no_video
        basis = f"{w}x{h}x({FPS_OUT}x{seconds}+1)/1024 tokens x ${rate_no_video}/M (UNVERIFIED rate)"
    return {"resolution": resolution, "ratio": ratio, "size": [w, h], "seconds": seconds, "video_input_s": video_input_s,
            "tokens": round(t), "usd": round(usd, 3), "basis": basis}


def validate(task, media=None):
    """Check a planned seedance_create_video argument dict against our connection. media: {path_or_url:
    {"kind": "image|video|audio", "width", "height", "fps", "seconds", "mb", "local": bool}}.
    Returns (errors, warnings). Errors would be rejected by the server or BytePlus; warnings are our policy."""
    media = media or {}
    E, W = [], []
    C = CONNECTION
    refs = any(task.get(k) for k in ("image_references", "video_references", "audio_references"))
    if (task.get("first_frame") or task.get("last_frame")) and refs:
        E.append("first_frame/last_frame cannot be combined with *_references (one input shape per task)")
    if task.get("last_frame") and not task.get("first_frame"):
        E.append("last_frame requires first_frame")
    if task.get("first_frame") and task.get("ratio", "adaptive") != "adaptive":
        E.append("first/last-frame tasks require ratio 'adaptive' (output ratio follows the first frame)")
    d = task.get("duration")
    tt = task.get("omni_reference_task_type")
    if tt == "edit":
        if d != -1:
            E.append("edit requires duration -1 (output keeps the input video's length, within 0.4 s)")
        if task.get("ratio", "adaptive") != "adaptive":
            E.append("edit requires ratio 'adaptive'")
        if not task.get("video_references"):
            E.append("edit requires a reference video")
    elif tt == "extend" and task.get("ratio", "adaptive") != "adaptive":
        E.append("extend requires ratio 'adaptive'")
    if d is None:
        W.append("duration not stated: Seedance 2.5 defaults to -1 (up to 30 s, billed per second). State it.")
    elif d != -1 and not (C["duration"][0] <= d <= C["duration"][1]):
        E.append(f"duration {d} outside {C['duration']}")
    if d == -1 and tt != "edit":
        W.append("duration -1 lets the model choose up to 30 s: cost is unbounded for planning")
    res = task.get("resolution", "720p")
    if res not in C["resolutions"]:
        E.append(f"resolution {res} not accepted by our connection {C['resolutions']}")
    if res == "1080p":
        W.append("1080p output is 1920 px wide: STARFRAME rule 3 needs the Director's recorded approval")
    if task.get("seed") is not None or task.get("camera_fixed") is not None:
        E.append("seed / camera_fixed are not supported on Seedance 2.5 (state camera behaviour in the prompt)")
    if task.get("generate_audio") is not False:
        W.append("generate_audio defaults to true on 2.5: pass false for silent picture tests")
    for k, lim in (("image_references", C["max_ref_images"]), ("video_references", C["max_ref_videos"]),
                   ("audio_references", C["max_ref_audios"])):
        if len(task.get(k) or []) > lim:
            E.append(f"{k}: {len(task[k])} > {lim}")
    vids = task.get("video_references") or []
    total = 0.0
    for v in vids:
        m = media.get(v, {})
        if m.get("local", not str(v).startswith(("https://", "asset://"))):
            E.append(f"reference video {v} is a local file: our connection takes only a public https URL or "
                     f"asset:// ID (hosting it = sending client material outside: Director decision)")
        if m:
            px = m["width"] * m["height"]
            if px < C["ref_video_min_pixels"]:
                E.append(f"reference video {v}: {m['width']}x{m['height']} = {px} px < {C['ref_video_min_pixels']} minimum")
            if not (C["ref_video_fps"][0] <= m.get("fps", 24) <= C["ref_video_fps"][1]):
                E.append(f"reference video {v}: fps {m['fps']} outside {C['ref_video_fps']}")
            lo, hi = C["edit_video_clip_s"] if tt == "edit" else C["ref_video_clip_s"]
            if not (lo <= m["seconds"] <= hi):
                E.append(f"reference video {v}: {m['seconds']} s outside {lo}-{hi} s")
            if m.get("mb", 0) > C["video_max_mb"]:
                E.append(f"reference video {v}: {m['mb']} MB > {C['video_max_mb']} MB")
            total += m["seconds"]
    if total > C["max_ref_media_s"]:
        E.append(f"reference video total {total} s > {C['max_ref_media_s']} s")
    for k in ("first_frame", "last_frame"):
        if task.get(k):
            _check_image(task[k], media, E)
    for im in task.get("image_references") or []:
        _check_image(im, media, E)
    return E, W


def _check_image(p, media, E):
    m = media.get(p)
    if not m:
        return
    lo, hi = CONNECTION["image_side_px"]
    if not (lo <= m["width"] <= hi and lo <= m["height"] <= hi):
        E.append(f"image {p}: {m['width']}x{m['height']} outside {lo}-{hi} px per side")
    asp = m["width"] / m["height"]
    if not (CONNECTION["image_aspect"][0] <= asp <= CONNECTION["image_aspect"][1]):
        E.append(f"image {p}: aspect {asp:.2f} outside {CONNECTION['image_aspect']}")
    if m.get("mb", 0) > CONNECTION["image_max_mb"]:
        E.append(f"image {p}: {m['mb']} MB > {CONNECTION['image_max_mb']} MB")


if __name__ == "__main__":
    for r in ("480p", "720p"):
        for s in (4, 5):
            print(estimate(r, "16:9", s), estimate(r, "16:9", s, video_input_s=s), sep="\n")
    _ = math
