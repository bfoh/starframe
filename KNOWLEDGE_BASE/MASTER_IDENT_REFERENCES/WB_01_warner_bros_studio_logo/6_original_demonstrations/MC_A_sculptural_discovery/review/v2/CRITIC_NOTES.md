# Zero-context critic: MC-A v2 (22 Nov 2026)

Evidence only, from an AI critic that had not seen the plan or code. **Not approval, not a score.**

## Three most important issues (critic's ranking)
1. **Beat structure collapsed. Blocks, against intent.**
   - Terrace lighting (f25–53) and the camera's fastest travel (f29–55) share one window.
   - "Light reveals, then the camera drifts back" never reads; rings "lighting" and rings "entering frame" happen together.
2. **Speed discontinuity at about f35.**
   - The pixel pan speed spikes to 47 %W/s, then stays about 2× higher; smaller kinks at f49–50, f55–56 and f70.
   - Critic's own caveat: it "may be partly an artefact … the third arc lighting".
   - My check (MEASURED): camera_qc on the exported track finds no acceleration, jerk or angular kick anywhere. The camera
     path is min-jerk smooth, so the spike is light change contaminating the pixel estimator, not a camera kick. Normal
     speed will tell.
3. **The end does not deliver "the whole form, held".**
   - The creep lasts to about f115–120, leaving about 1 s of true hold.
   - The right half of the face and the right silhouette are lost in black (Cycles f144).
   - The near-white, cool plinth, the cool floor pool and the top-rim specular pull the eye from the bronze.

## Further issues
- **f1–12:** a broad lit, grooved band is visible from frame 1, so the opening is not "only thin glints".
- **Three-axis move:** dolly, truck and orbit at once; busier than "drift back"; peak travel early.
- **f66–73:** a small luma bump as the plinth and the cool floor pool enter frame.
- **Material:** lathe grooves strong at f36, gone at f72, faint at f144; hue copper-orange more than bronze; f72 shows
  doubled rim arcs (motion blur?).
- **Process note:** EEVEE strips are much darker than Cycles on the terrace faces. Light timing should be rechecked on a
  Cycles sequence.
