"""Controlled bloom + title compositing in the Blender 3.6 compositor.
Parameters are data (dict / JSON), so a production tunes them without code.

    import title_comp as TC
    TC.build_comp(params={"bloom": {"threshold": 1.5}}, preset="controlled",
                  out_dir=OUT, reference=True, branches={"overglow": "overglow"}, raw_exr=True)
    # later, without re-rendering:
    TC.recomposite(OUT + "/raw/raw0001.exr", OUT + "/regrade.png", params={...})

Chain (scene-linear, before the view transform):
    Render Layers -> [overlay if before_bloom] -> Glare FOG_GLOW (bloom)
      -> [overlay] -> vignette (multiply) -> grain (multiply) -> Composite
Branches write the same frame with other parameters through File Output
nodes in the SAME render (no second Cycles render):
    reference=True  -> OUT/reference/fNNNN.png: identical chain, bloom off.
                       light_qc --ref uses it for LEGIBILITY.
    branches={...}  -> OUT/<name>/fNNNN.png (e.g. the over-glow negative control)
    raw_exr=True    -> OUT/raw/rawNNNN.exr: linear render for recomposite()

VERIFIED in Blender 3.6.23 (20 Nov 2026; recipes references/controlled-bloom.md and
references/title-compositing.md):
- Glare types are GHOSTS, STREAKS, FOG_GLOW, SIMPLE_STAR. There is no BLOOM
  type in 3.6: bloom here is FOG_GLOW.
- Glare `mix` (FOG_GLOW, 8.0 dot on 0.1 background, threshold 1): -1 = original
  only; -1 < mix <= 0 = original + (1 + mix) * glare (additive); mix > 0 =
  (1 - mix) * original + glare, i.e. it DIMS the picture: refused here unless
  allow_dimming=True.
- `threshold` is scene-linear; the bright pass subtracts it.
- `size` 6..9: 9 lets the glow cover the whole image (relative to image size,
  so the look holds from 480 px to 1920 px).
- File Output PNGs carry the same view transform as the Composite (byte
  identical in the probe), so branches are comparable with the main frame.
- bl.set_stage() leaves scene.use_nodes / render.use_compositing untouched;
  --factory-startup has use_nodes False: ensure_compositing() switches it on.
- A compositor tree without a Render Layers node composites without
  rendering (0.09 s probe): recomposite() regrades a raw EXR in seconds.
- The compositor's NOISE texture differs on every render (not reproducible),
  so grain is a seeded numpy image shifted per frame by keyed offsets.
"""
import copy
import json
import math
import os

GLARE_TYPES_36 = ("GHOSTS", "STREAKS", "FOG_GLOW", "SIMPLE_STAR")

DEFAULTS = {
    # bloom: None disables. mix in [-1, 0]: added glow = (1 + mix) x glare.
    "bloom": {"type": "FOG_GLOW", "threshold": 1.0, "mix": -0.8, "size": 7, "quality": "HIGH"},
    # vignette: corners multiplied by (1 - amount); falloff (smoothstep) starts
    # at `start` x the half-diagonal and reaches the corners.
    "vignette": {"amount": 0.18, "start": 0.55},
    # grain: multiplicative, img * (1 + amount * g), g ~ N(0, 1) per pixel,
    # smoothed over size_px; new offset every frame (seeded, reproducible).
    "grain": {"amount": 0.0, "size_px": 1.0, "seed": 7},
    # overlay: an RGBA image (title card, credit) placed over the plate.
    "overlay": None,
}
OVERLAY_DEFAULTS = {"path": None, "x": 0.5, "y": 0.5, "scale": 1.0, "opacity": 1.0, "gain": 1.0,
                    "before_bloom": False}

PRESETS = {
    "off": {"bloom": None},
    # bloom only on what is hotter than diffuse white in scene-linear terms
    # (bevel lines, practical lenses); +20 % glow, medium radius.
    "controlled": {"bloom": {"threshold": 1.0, "mix": -0.8, "size": 7}},
    # A VISIBLE halo hugging the letters (faces glow too). Measured on the
    # demo title frame (20 Nov 2026): GLOW-HALO 0.221, LEGIBILITY 0.846, i.e.
    # within budget and legible by eye. A comparison point for the Director,
    # NOT a negative control (it was v1 of "overglow" and measured PASS).
    "halo": {"bloom": {"threshold": 0.15, "mix": 0.0, "size": 9}},
    # NEGATIVE CONTROL: everything glows (threshold 0), +100 %, whole-frame
    # radius. Measured: GLOW-HALO 0.265, LEGIBILITY 0.742 -> FAIL.
    "overglow": {"bloom": {"threshold": 0.0, "mix": 0.0, "size": 9}},
}

_KEYS = {
    "bloom": {"type", "threshold", "mix", "size", "quality", "iterations", "fade", "streaks", "angle_offset",
              "color_modulation"},
    "vignette": {"amount", "start"},
    "grain": {"amount", "size_px", "seed"},
    "overlay": set(OVERLAY_DEFAULTS),
}


# --------------------------------------------------------- params (pure)

def merge(base, over):
    """Deep merge: dict values merge, anything else (incl. None) replaces."""
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def validate(P, allow_dimming=False):
    for k in P:
        if k not in _KEYS:
            raise ValueError(f"unknown comp section {k!r} (known: {sorted(_KEYS)})")
        if P[k] is None:
            continue
        bad = set(P[k]) - _KEYS[k]
        if bad:
            raise ValueError(f"unknown {k} keys {sorted(bad)}")
    b = P.get("bloom")
    if b:
        if b["type"] not in GLARE_TYPES_36:
            raise ValueError(f"glare type {b['type']!r} not in Blender 3.6 ({GLARE_TYPES_36}); "
                             "BLOOM exists only from 4.2: use FOG_GLOW")
        if not -1.0 <= b["mix"] <= 1.0:
            raise ValueError("bloom.mix must be in [-1, 1]")
        if b["mix"] > 0 and not allow_dimming:
            raise ValueError("bloom.mix > 0 dims the original image (measured): use -1..0 for titles")
        if not 6 <= int(b["size"]) <= 9:
            raise ValueError("bloom.size must be 6..9 (Blender 3.6)")
        if b["threshold"] < 0:
            raise ValueError("bloom.threshold must be >= 0 (scene-linear)")
    v = P.get("vignette")
    if v and not (0.0 <= v["amount"] <= 1.0 and 0.0 <= v["start"] < 1.0):
        raise ValueError("vignette.amount in [0, 1], vignette.start in [0, 1)")
    g = P.get("grain")
    if g and not 0.0 <= g["amount"] <= 0.2:
        raise ValueError("grain.amount in [0, 0.2] (multiplicative, per-pixel std)")
    o = P.get("overlay")
    if o and not o.get("path"):
        raise ValueError("overlay needs a path")
    return P


def resolve(params=None, preset="controlled", allow_dimming=False):
    """DEFAULTS <- PRESETS[preset] <- params (dict or path to a JSON file)."""
    if isinstance(params, str):
        with open(params) as fh:
            params = json.load(fh)
    P = merge(DEFAULTS, PRESETS[preset] if preset else {})
    P = merge(P, params or {})
    if P.get("overlay"):
        P["overlay"] = merge(OVERLAY_DEFAULTS, P["overlay"])
    return validate(P, allow_dimming)


def reference_of(P):
    """Same chain with the bloom off: the LEGIBILITY reference."""
    R = copy.deepcopy(P)
    R["bloom"] = None
    return R


def added_glow(P):
    b = P.get("bloom")
    return 0.0 if not b else (1.0 + b["mix"]) if b["mix"] <= 0 else 1.0


# --------------------------------------------------------- Blender side

def ensure_compositing(scene=None):
    """bl.set_stage leaves the compositor alone and factory startup has
    use_nodes off: switch both on and return the node tree."""
    import bpy
    sc = scene or bpy.context.scene
    sc.use_nodes = True
    sc.render.use_compositing = True
    return sc.node_tree


class compositing_disabled:
    """with compositing_disabled(scene): ...  (alpha masks, raw renders)"""

    def __init__(self, scene=None):
        import bpy
        self.sc = scene or bpy.context.scene

    def __enter__(self):
        self.saved = self.sc.render.use_compositing
        self.sc.render.use_compositing = False
        return self.sc

    def __exit__(self, *exc):
        self.sc.render.use_compositing = self.saved
        return False


def _float_image(name, arr):
    """RGBA float image from an (H, W) or (H, W, 3) array (row 0 = top), packed
    so it is saved inside the .blend."""
    import bpy
    import numpy as np
    h, w = arr.shape[:2]
    old = bpy.data.images.get(name)
    if old:
        bpy.data.images.remove(old)
    # VERIFIED 3.6.23 (20 Nov 2026): changing colorspace_settings on a
    # generated image AFTER writing pixels regenerates it (all zeros), and
    # pack() on a generated image does nothing unless file_format is set.
    # Float buffers are Linear by default; pack as OpenEXR (values < 0 and
    # > 1 survive, which the grain field needs).
    im = bpy.data.images.new(name, w, h, alpha=True, float_buffer=True)
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = arr[..., None] if arr.ndim == 2 else arr
    im.pixels.foreach_set(px[::-1].ravel())   # Blender rows start at the bottom
    im.file_format = "OPEN_EXR"
    im.pack()
    return im


def vignette_mask(w, h, start=0.55):
    """1 inside `start` x half-diagonal, smoothstep to 0 at the corners."""
    import numpy as np
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot(xx + 0.5 - w / 2, yy + 0.5 - h / 2) / math.hypot(w / 2, h / 2)
    f = np.clip((r - start) / (1 - start), 0, 1)
    return 1.0 - f * f * (3 - 2 * f)


def grain_field(w, h, seed=7, size_px=1.0):
    """1 + g, g ~ N(0, 1) (smoothed over size_px, renormalised to unit std)."""
    import numpy as np
    rng = np.random.default_rng(int(seed))
    g = rng.standard_normal((h, w)).astype(np.float32)
    for _ in range(max(0, int(round(size_px)) - 1)):
        g = (np.roll(g, 1, 0) + 2 * g + np.roll(g, -1, 0)) / 4
        g = (np.roll(g, 1, 1) + 2 * g + np.roll(g, -1, 1)) / 4
    g /= max(float(g.std()), 1e-6)
    return 1.0 + g


def _res(sc):
    pct = sc.render.resolution_percentage / 100.0
    return int(round(sc.render.resolution_x * pct)), int(round(sc.render.resolution_y * pct))


def _overlay(nt, sock, ov, sc, x):
    import bpy
    img = bpy.data.images.load(ov["path"], check_existing=True)
    im = nt.nodes.new("CompositorNodeImage")
    im.image = img
    im.location = (x, -500)
    fit = nt.nodes.new("CompositorNodeScale")
    fit.space, fit.frame_method = "RENDER_SIZE", "FIT"
    rel = nt.nodes.new("CompositorNodeScale")
    rel.space = "RELATIVE"
    rel.inputs["X"].default_value = rel.inputs["Y"].default_value = ov["scale"]
    tr = nt.nodes.new("CompositorNodeTranslate")
    w, h = _res(sc)
    tr.inputs["X"].default_value = (ov["x"] - 0.5) * w
    tr.inputs["Y"].default_value = (ov["y"] - 0.5) * h
    gain = nt.nodes.new("CompositorNodeMixRGB")
    gain.blend_type = "MULTIPLY"
    gain.inputs[0].default_value = 1.0
    gain.inputs[2].default_value = (ov["gain"],) * 3 + (1.0,)
    ao = nt.nodes.new("CompositorNodeAlphaOver")
    ao.inputs[0].default_value = ov["opacity"]
    L = nt.links.new
    L(im.outputs["Image"], fit.inputs[0])
    L(fit.outputs[0], rel.inputs[0])
    L(rel.outputs[0], tr.inputs[0])
    L(tr.outputs[0], gain.inputs[1])
    L(sock, ao.inputs[1])
    L(gain.outputs[0], ao.inputs[2])
    for i, n in enumerate((fit, rel, tr, gain, ao)):
        n.location = (x + 180 * (i + 1), -500)
    return ao.outputs[0]


def _chain(nt, src, P, sc, tag, y=0):
    """Build one grading chain from socket src; return the output socket."""
    import bpy
    L = nt.links.new
    sock, x = src, 200
    ov = P.get("overlay")
    if ov and ov["before_bloom"]:
        sock = _overlay(nt, sock, ov, sc, x)
    b = P.get("bloom")
    if b:
        g = nt.nodes.new("CompositorNodeGlare")
        g.name = g.label = f"SF_Bloom_{tag}"
        g.glare_type = b["type"]
        g.quality = b["quality"]
        g.mix = b["mix"]
        g.threshold = b["threshold"]
        g.size = int(b["size"])
        for k in ("iterations", "fade", "streaks", "angle_offset", "color_modulation"):
            if k in b:
                setattr(g, k, b[k])
        g.location = (x, y)
        L(sock, g.inputs["Image"])
        sock = g.outputs["Image"]
    if ov and not ov["before_bloom"]:
        sock = _overlay(nt, sock, ov, sc, x + 200)
    w, h = _res(sc)
    v = P.get("vignette")
    if v and v["amount"] > 0:
        name = f"SF_Vignette_{w}x{h}_{v['start']:.3f}"
        img = bpy.data.images.get(name) or _float_image(name, vignette_mask(w, h, v["start"]))
        im = nt.nodes.new("CompositorNodeImage")
        im.image = img
        im.location = (x + 400, y - 250)
        mx = nt.nodes.new("CompositorNodeMixRGB")
        mx.name = mx.label = f"SF_Vignette_{tag}"
        mx.blend_type = "MULTIPLY"
        mx.inputs[0].default_value = v["amount"]
        mx.location = (x + 600, y)
        L(sock, mx.inputs[1])
        L(im.outputs["Image"], mx.inputs[2])
        sock = mx.outputs["Image"]
    gr = P.get("grain")
    if gr and gr["amount"] > 0:
        name = f"SF_Grain_{w}x{h}_{gr['seed']}_{gr['size_px']}"
        img = bpy.data.images.get(name) or _float_image(name, grain_field(w, h, gr["seed"], gr["size_px"]))
        im = nt.nodes.new("CompositorNodeImage")
        im.image = img
        im.location = (x + 600, y - 250)
        tr = nt.nodes.new("CompositorNodeTranslate")
        tr.name = tr.label = f"SF_GrainShift_{tag}"
        tr.wrap_axis = "BOTH"
        tr.location = (x + 800, y - 250)
        import random
        rnd = random.Random(int(gr["seed"]))
        for f in range(sc.frame_start, sc.frame_end + 1):
            tr.inputs["X"].default_value = float(rnd.randrange(w))
            tr.inputs["Y"].default_value = float(rnd.randrange(h))
            tr.inputs["X"].keyframe_insert("default_value", frame=f)
            tr.inputs["Y"].keyframe_insert("default_value", frame=f)
        mx = nt.nodes.new("CompositorNodeMixRGB")
        mx.name = mx.label = f"SF_Grain_{tag}"
        mx.blend_type = "MULTIPLY"
        mx.inputs[0].default_value = gr["amount"]
        mx.location = (x + 1000, y)
        L(im.outputs["Image"], tr.inputs["Image"])
        L(sock, mx.inputs[1])
        L(tr.outputs["Image"], mx.inputs[2])
        sock = mx.outputs["Image"]
    return sock


def _constant_keys(nt):
    ad = nt.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


def _file_output(nt, base, slot, fmt="PNG", loc=(1600, 0)):
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.base_path = base
    fo.file_slots[0].path = slot
    fo.format.file_format = fmt
    if fmt == "PNG":
        fo.format.color_mode, fo.format.color_depth = "RGB", "8"
    else:
        fo.format.color_mode, fo.format.color_depth = "RGB", "16"
        fo.format.exr_codec = "ZIP"
    fo.location = loc
    return fo


def build_comp(scene=None, params=None, preset="controlled", out_dir=None, reference=False, branches=None,
               raw_exr=False, allow_dimming=False):
    """Replace the scene's compositor with the graded chain. Call it AFTER
    bl.set_stage (the vignette/grain images are made at the render size):
    in demos use spec["after_stage"].

    params     dict or JSON path merged over DEFAULTS <- PRESETS[preset]
    reference  also write OUT/reference/fNNNN.png = same chain, bloom off
    branches   {name: preset name | params dict}: extra variants of the same
               render, OUT/<name>/fNNNN.png (dicts are merged over DEFAULTS)
    raw_exr    write OUT/raw/rawNNNN.exr (linear, half float) for recomposite()
    Returns dict(params, branches, outputs). The resolved parameters are also
    stored on the scene (scene["sf_comp"]) and in OUT/comp_params.json."""
    import bpy
    sc = scene or bpy.context.scene
    P = resolve(params, preset, allow_dimming)
    nt = ensure_compositing(sc)
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    rl.location = (-200, 0)
    comp = nt.nodes.new("CompositorNodeComposite")
    comp.location = (1800, 0)
    nt.links.new(_chain(nt, rl.outputs["Image"], P, sc, "main"), comp.inputs["Image"])
    allb = {}
    if reference:
        allb["reference"] = reference_of(P)
    for name, bp in (branches or {}).items():
        allb[name] = resolve(None, bp, allow_dimming=True) if isinstance(bp, str) else \
            resolve(bp, None, allow_dimming=True)
    outputs = {}
    if (allb or raw_exr) and not out_dir:
        raise ValueError("branches / reference / raw_exr need out_dir")
    for i, (name, BP) in enumerate(allb.items()):
        s = _chain(nt, rl.outputs["Image"], BP, sc, name, y=-700 * (i + 1))
        fo = _file_output(nt, os.path.join(out_dir, name), "f", loc=(1800, -700 * (i + 1)))
        nt.links.new(s, fo.inputs[0])
        outputs[name] = os.path.join(out_dir, name)
    if raw_exr:
        fo = _file_output(nt, os.path.join(out_dir, "raw"), "raw", fmt="OPEN_EXR", loc=(400, 400))
        nt.links.new(rl.outputs["Image"], fo.inputs[0])
        outputs["raw"] = os.path.join(out_dir, "raw")
    _constant_keys(nt)
    record = {"params": P, "branches": allb, "added_glow": added_glow(P), "resolution": list(_res(sc))}
    sc["sf_comp"] = json.dumps(record)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "comp_params.json"), "w") as fh:
            json.dump(record, fh, indent=1)
    return {"params": P, "branches": allb, "outputs": outputs}


def recomposite(src, out_png, params=None, preset="controlled", like_scene=None, frame=1, allow_dimming=False):
    """Regrade a linear EXR (raw_exr output) without rendering: a temporary
    scene whose compositor has no Render Layers node (composites in well
    under a second at 480x270). Colour management is copied from like_scene
    (default: the current scene). Returns out_png."""
    import bpy
    from starframe import bl
    base = like_scene or bpy.context.scene
    P = resolve(params, preset, allow_dimming)
    img = bpy.data.images.load(src, check_existing=False)
    sc = bpy.data.scenes.new("SF_Recomp")
    try:
        sc.render.resolution_x, sc.render.resolution_y = img.size
        sc.render.resolution_percentage = 100
        sc.frame_start = sc.frame_end = frame
        sc.view_settings.view_transform = base.view_settings.view_transform
        sc.view_settings.look = base.view_settings.look
        sc.view_settings.exposure = base.view_settings.exposure
        sc.view_settings.gamma = base.view_settings.gamma
        sc.display_settings.display_device = base.display_settings.display_device
        sc.render.image_settings.file_format = "PNG"
        sc.render.image_settings.color_mode = "RGB"
        sc.render.image_settings.color_depth = "8"
        nt = ensure_compositing(sc)
        nt.nodes.clear()
        im = nt.nodes.new("CompositorNodeImage")
        im.image = img
        comp = nt.nodes.new("CompositorNodeComposite")
        nt.links.new(_chain(nt, im.outputs["Image"], P, sc, "recomp"), comp.inputs["Image"])
        _constant_keys(nt)
        sc.render.filepath = out_png
        bl.guard_resolution(sc)
        bpy.ops.render.render(write_still=True, scene=sc.name)
    finally:
        bpy.data.scenes.remove(sc)
        bpy.data.images.remove(img)
    return out_png
