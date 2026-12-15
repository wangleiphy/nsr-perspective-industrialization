"""Shared drawing helpers for the 'rising tide' figures (pure SVG, no dependencies)."""
import math
import random

# ---- palette: ukiyo-e Prussian blues on warm paper, plus the talk's red ----
PAPER = "#F4EEE2"
INK = "#1E2638"
SOFT = "#5A6272"
DEEP = "#123056"
MID = "#24507F"
LIGHT = "#6F9AC0"
PALE = "#BFD3E3"
FOAM = "#FBF8F0"
RED = "#B23A2B"
LAND = "#ECE4D3"
LAND2 = "#E3D9C4"
HATCH = "#CFC4AE"

SERIF = "Baskerville, 'Hoefler Text', Palatino, Georgia, serif"


def fmt(v):
    return f"{v:.1f}"


class Box:
    """Map canonical wave coordinates (x right, y up, base at y=0) to the canvas."""

    def __init__(self, x0, base, w, h, flip=False):
        self.x0, self.base, self.w, self.h, self.flip = x0, base, w, h, flip

    def p(self, x, y):
        if self.flip:
            x = 1.05 - x
        return f"{fmt(self.x0 + self.w * x)},{fmt(self.base - self.h * y)}"


# canonical breaking wave: list of cubic segments after the start point
BACK = [((0.25, 0.04), (0.38, 0.55), (0.55, 0.88))]
TOP = [((0.66, 1.08), (0.90, 1.06), (0.97, 0.84)),
       ((1.01, 0.70), (0.93, 0.60), (0.84, 0.66)),
       ((0.80, 0.69), (0.78, 0.62), (0.83, 0.57))]
FACE = [((0.90, 0.48), (0.86, 0.28), (0.90, 0.15)),
        ((0.93, 0.06), (0.98, 0.01), (1.05, 0.0))]


def _segs(b, segs):
    return " ".join("C " + " ".join(b.p(*q) for q in s) for s in segs)


def breaker(uid, x0, base, w, h, flip=False, seed=1, body=MID, dark=DEEP,
            stripe=LIGHT, spray=True, opacity=1.0):
    """A Hokusai-style curling wave. Returns SVG markup."""
    b = Box(x0, base, w, h, flip)
    rnd = random.Random(seed)
    outline = (f"M {b.p(0, 0)} {_segs(b, BACK)} {_segs(b, TOP)} {_segs(b, FACE)} "
               f"L {b.p(0, 0)} Z")
    out = [f'<g opacity="{opacity}">',
           f'<clipPath id="clip-{uid}"><path d="{outline}"/></clipPath>',
           f'<linearGradient id="bg-{uid}" x1="0" y1="0" x2="0" y2="1">'
           f'<stop offset="0" stop-color="{stripe}"/><stop offset="0.35" stop-color="{body}"/>'
           f'<stop offset="1" stop-color="{body}"/></linearGradient>',
           f'<path d="{outline}" fill="url(#bg-{uid})"/>']
    # darker hollow under the curl, fading toward the trough
    out.append(f'<linearGradient id="hg-{uid}" x1="0" y1="0" x2="0" y2="1">'
               f'<stop offset="0" stop-color="{dark}"/><stop offset="1" stop-color="{body}" stop-opacity="0"/>'
               f'</linearGradient>')
    hollow = (f"M {b.p(0.83, 0.57)} C {b.p(0.90, 0.48)} {b.p(0.86, 0.28)} {b.p(0.90, 0.15)} "
              f"C {b.p(0.93, 0.06)} {b.p(0.98, 0.01)} {b.p(1.05, 0.0)} L {b.p(0.66, 0.0)} "
              f"C {b.p(0.70, 0.25)} {b.p(0.74, 0.50)} {b.p(0.83, 0.57)} Z")
    out.append(f'<path d="{hollow}" fill="url(#hg-{uid})" clip-path="url(#clip-{uid})"/>')
    # striations parallel to the back of the wave
    g = [f'<g clip-path="url(#clip-{uid})" fill="none" stroke="{stripe}" stroke-linecap="round">']
    for k in range(1, 9):
        dx, sy = 0.055 * k, 1 - 0.075 * k
        if sy <= 0.15:
            break
        pts = [(0.0 + dx, 0.0), (0.25 + dx, 0.04 * sy), (0.38 + dx, 0.55 * sy), (0.55 + dx * 0.6, 0.88 * sy)]
        d = f"M {b.p(*pts[0])} C {b.p(*pts[1])} {b.p(*pts[2])} {b.p(*pts[3])}"
        g.append(f'<path d="{d}" stroke-width="{fmt(max(1.2, 3.2 - 0.25 * k))}" opacity="{0.85 - 0.06 * k:.2f}"/>')
    g.append("</g>")
    out += g
    # foam lip along the crest
    lip = f"M {b.p(0.47, 0.76)} C {b.p(0.50, 0.82)} {b.p(0.52, 0.85)} {b.p(0.55, 0.88)} {_segs(b, TOP[:2])}"
    out.append(f'<path d="{lip}" fill="none" stroke="{FOAM}" stroke-width="{fmt(max(3, h * 0.045))}" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')
    # claws: foam fingers hanging from the lip
    def bez(p0, p1, p2, p3, t):
        return tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * c + 3 * (1 - t) * t ** 2 * d + t ** 3 * e
                     for a, c, d, e in zip(p0, p1, p2, p3))
    segs = [((0.55, 0.88),) + TOP[0], ((0.97, 0.84),) + TOP[1]]
    def tan(p0, p1, p2, p3, t):
        return tuple(3 * (1 - t) ** 2 * (c - a) + 6 * (1 - t) * t * (d - c) + 3 * t ** 2 * (e - d)
                     for a, c, d, e in zip(p0, p1, p2, p3))
    stations = [(0, t) for t in (0.10, 0.24, 0.38, 0.52, 0.66, 0.80, 0.93)] + \
               [(1, t) for t in (0.12, 0.30, 0.48, 0.66)]
    for si, t in stations:
        px, py = bez(*segs[si], t)
        tx, ty = tan(*segs[si], t)
        n = math.hypot(tx, ty) or 1
        tx, ty = tx / n, ty / n
        out.append(_finger(b, px, py, tx, ty, 0.085 + 0.04 * rnd.random(), 0.026, flip_side=(si == 1)))
    if spray:
        for _ in range(int(26 * w / 400)):
            t = rnd.random()
            cx, cy = bez(*segs[0], 0.3 + 0.7 * t) if rnd.random() < 0.7 else bez(*segs[1], t)
            cx += rnd.uniform(-0.02, 0.10)
            cy += rnd.uniform(0.02, 0.16)
            r = rnd.uniform(1.4, 4.2) * (h / 250)
            out.append(f'<circle cx="{b.p(cx, cy).split(",")[0]}" cy="{b.p(cx, cy).split(",")[1]}" '
                       f'r="{fmt(r)}" fill="{FOAM}"/>')
    out.append("</g>")
    return "\n".join(out)


def _finger(b, px, py, tx, ty, L, wd, flip_side=False):
    """A filled foam finger growing outward from the crest and curling down (canonical coords)."""
    nx, ny = -ty, tx                      # outward normal (left of travel, y up)
    gx, gy = (tx * 0.5, -1.0)            # curl forward and down
    tipx = px + nx * L * 0.55 + gx * L * 0.6
    tipy = py + ny * L * 0.55 + gy * L * 0.6
    ax, ay = px + tx * wd, py + ty * wd
    cx_, cy_ = px - tx * wd, py - ty * wd
    c1 = (px + nx * L * 0.9 + tx * L * 0.25, py + ny * L * 0.9 + ty * L * 0.25)
    c2 = (px + nx * L * 0.45 - tx * L * 0.05, py + ny * L * 0.45 - ty * L * 0.05)
    d = (f"M {b.p(ax, ay)} Q {b.p(*c1)} {b.p(tipx, tipy)} Q {b.p(*c2)} {b.p(cx_, cy_)} Z")
    return f'<path d="{d}" fill="{FOAM}"/>'


def wavelet(x, y, w, h, fill=MID, foam=FOAM):
    """A small rolling wave on the sea surface."""
    d = (f"M {fmt(x)},{fmt(y)} C {fmt(x + w * .3)},{fmt(y - h * .1)} {fmt(x + w * .45)},{fmt(y - h)} "
         f"{fmt(x + w * .7)},{fmt(y - h)} C {fmt(x + w * .85)},{fmt(y - h)} {fmt(x + w * .9)},{fmt(y - h * .6)} "
         f"{fmt(x + w * .8)},{fmt(y - h * .45)} C {fmt(x + w * .9)},{fmt(y - h * .3)} {fmt(x + w * .95)},{fmt(y)} "
         f"{fmt(x + w)},{fmt(y)} Z")
    lip = (f"M {fmt(x + w * .45)},{fmt(y - h * .85)} C {fmt(x + w * .55)},{fmt(y - h * 1.02)} "
           f"{fmt(x + w * .85)},{fmt(y - h * 1.02)} {fmt(x + w * .82)},{fmt(y - h * .5)}")
    return (f'<path d="{d}" fill="{fill}"/>'
            f'<path d="{lip}" fill="none" stroke="{foam}" stroke-width="{fmt(max(1.5, h * .08))}" '
            f'stroke-linecap="round"/>')


def surface(x0, x1, y, amp=4, period=60, phase=0.0):
    """Gently undulating sea surface polyline points from x0 to x1."""
    pts = []
    x = x0
    while x <= x1 + 1e-6:
        pts.append((x, y + amp * math.sin(2 * math.pi * (x / period) + phase)))
        x += 6
    return pts


def poly(pts):
    return " ".join(f"{fmt(a)},{fmt(b)}" for a, b in pts)


def hatch_pattern(pid, color=HATCH, spacing=7, width=0.8, angle=0):
    return (f'<pattern id="{pid}" patternUnits="userSpaceOnUse" width="{spacing}" height="{spacing}" '
            f'patternTransform="rotate({angle})"><line x1="0" y1="0" x2="0" y2="{spacing}" '
            f'stroke="{color}" stroke-width="{width}"/></pattern>')


def text(x, y, s, size=24, fill=INK, anchor="start", weight="normal", style="normal",
         family=SERIF, extra=""):
    return (f'<text x="{fmt(x)}" y="{fmt(y)}" font-family="{family}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" font-style="{style}" {extra}>{s}</text>')


def svg(w, h, body, bg=PAPER):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')
