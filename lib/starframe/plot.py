"""Tiny PIL line charts for QC reports (matplotlib is not installed)."""
from PIL import Image, ImageDraw

PALETTE = [(70, 140, 230), (235, 120, 50), (60, 170, 110), (200, 70, 160), (150, 150, 150)]


def chart(path, series, title="", width=900, row_h=170, marks=None, xlabel="frame"):
    """series: list of (label, xs, ys) — one panel per series, stacked.
    marks: optional list of x positions drawn as dashed verticals (cuts, beats)."""
    n = len(series)
    H = row_h * n + 40
    im = Image.new("RGB", (width, H), (250, 250, 248))
    d = ImageDraw.Draw(im)
    d.text((10, 8), title, fill=(20, 20, 20))
    for k, (label, xs, ys) in enumerate(series):
        top = 30 + k * row_h
        l, r, t, b = 70, width - 15, top + 18, top + row_h - 22
        d.rectangle([l, t, r, b], outline=(200, 200, 200))
        vals = [y for y in ys if y is not None]
        if not vals:
            d.text((l + 5, t + 5), f"{label}: no data", fill=(120, 0, 0))
            continue
        lo, hi = min(vals), max(vals)
        if hi - lo < 1e-12:
            hi, lo = hi + 1, lo - 1
        x0, x1 = min(xs), max(xs)
        if x1 == x0:
            x1 = x0 + 1

        def P(x, y):
            return l + (x - x0) / (x1 - x0) * (r - l), b - (y - lo) / (hi - lo) * (b - t)
        if lo < 0 < hi:
            _, yz = P(x0, 0)
            d.line([l, yz, r, yz], fill=(215, 215, 215))
        for m in marks or []:
            if x0 <= m <= x1:
                xm, _ = P(m, lo)
                for yy in range(int(t), int(b), 6):
                    d.line([xm, yy, xm, yy + 3], fill=(200, 60, 60))
        pts = [P(x, y) for x, y in zip(xs, ys) if y is not None]
        if len(pts) > 1:
            d.line(pts, fill=PALETTE[k % len(PALETTE)], width=2)
        d.text((l + 5, t - 15), label, fill=(30, 30, 30))
        d.text((5, t - 2), f"{hi:.3g}", fill=(90, 90, 90))
        d.text((5, b - 10), f"{lo:.3g}", fill=(90, 90, 90))
        d.text((l, b + 3), f"{x0:g}", fill=(90, 90, 90))
        d.text((r - 40, b + 3), f"{x1:g} {xlabel}", fill=(90, 90, 90))
    im.save(path)
    return path
