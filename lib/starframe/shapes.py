"""2D outlines (pure python). Polygons are lists of (x, y), counter-clockwise
for outer boundaries and clockwise for holes. Generic shapes only: client marks
(STARBOY emblem, HOME MADE logo) are never copied into the shared library;
studio-identity-typography/scripts/logo_reconstruct.py traces them in place."""
import math


def star(points=5, r_out=1.0, r_in=0.4, rot_deg=90.0):
    out = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot_deg) + i * math.pi / points
        out.append((r * math.cos(a), r * math.sin(a)))
    return out


def circle(r=1.0, n=64, cw=False):
    pts = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return pts[::-1] if cw else pts


def ring(r_out=1.0, r_in=0.8, n=96):
    """Annulus as [outer CCW, inner CW]."""
    return [circle(r_out, n), circle(r_in, n, cw=True)]


def rect(w, h, cx=0.0, cy=0.0):
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]


def signed_area(poly):
    return 0.5 * sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]))
