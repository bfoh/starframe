#!/usr/bin/env python3
"""Proof 03 depth-study sheets: three Workbench overview stills (study tints) + plan with camera path + placement table."""
import json, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "scripts")
import conv_layout as CL
NAMES = "TIPSY"
for x in "ABC":
    lay = json.load(open(f"layouts/{x}/layout.json"))
    plan = json.load(open(f"camera/{x}4/camera_plan.json"))
    loc = [r["loc"] for r in plan["frames"]]
    ticks = [(i, f"{plan['frames'][i]['f']/24:.0f}s") for i in range(0, len(loc), 24)]
    imgs = CL.study_images(lay, f"review/paths/{x}", paths=[{"name": f"{x}4", "loc": loc, "ticks": ticks}])
    views = [Image.open(f"stages/wb/depthstudy_{x}/frames/f{i:04d}.png").convert("RGB") for i in (1, 2, 3)]
    top = Image.open(imgs["top"]).convert("RGB")
    vw, vh = 640, 360
    sheet = Image.new("RGB", (2 * vw + 24, 30 + 2 * (vh + 22) + 300), (14, 14, 18))
    dr = ImageDraw.Draw(sheet)
    dr.text((8, 8), f"Proof 03 depth study, candidate {x} ({lay['name']}): Workbench study tints (internal colour coding: "
                    "T red, I yellow, P green, S blue, Y violet); 24 mm overview cameras", fill=(230, 230, 230))
    labs = ["high, left-front", "right flank", "low, behind C and 2 H left of its axis (near-convergence)"]
    pos = [(8, 30), (16 + vw, 30), (8, 30 + vh + 22)]
    for im, lab, (px_, py_) in zip(views, labs, pos):
        sheet.paste(im.resize((vw, vh), Image.LANCZOS), (px_, py_ + 16))
        dr.text((px_, py_), lab, fill=(240, 220, 150))
    tp = top.resize((vw, int(top.height * vw / top.width)), Image.LANCZOS)
    tp.thumbnail((vw, vh + 200))
    sheet.paste(tp, (16 + vw, 30 + vh + 22 + 16)); dr.text((16 + vw, 30 + vh + 22), "plan with camera path (1 dot per second)", fill=(240, 220, 150))
    y0 = 30 + 2 * (vh + 22) + 10
    dr.text((8, y0), "letter   k    dist C (m)  cap (m)  base z (m)  front y (m)  monolith (m)", fill=(220, 220, 220))
    for i, n in enumerate(NAMES):
        L = lay["letters"][n]
        dr.text((8, y0 + 18 * (i + 1)), f"  {n}    {L['k']:.2f}   {L['distance_from_hero_m']:8.1f}   {L['cap_height_m']:6.1f}"
                f"   {L['base_z_m']:7.1f}     {L['front_y_m']:8.1f}     {L['depth_m']:7.1f}", fill=(220, 220, 220))
    dr.text((8, y0 + 18 * 7), f"C = {np.round(np.array(lay['hero']['loc']), 1).tolist()} m, level, 40 mm", fill=(200, 200, 200))
    dr.text((8, y0 + 18 * 8), f"projection verify error {lay['verify_max_tan_error']:.1e} (tan units, MEASURED)", fill=(200, 200, 200))
    sheet = sheet.crop((0, 0, sheet.width, max(y0 + 18 * 10, 30 + vh + 22 + 16 + tp.height + 10)))
    sheet.save(f"review/depth_study/DEPTH_STUDY_{x}.png")
print("ok")
