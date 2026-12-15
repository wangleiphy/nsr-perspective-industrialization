"""Version C: the landscape of the sciences (continuing the 'rising tide' slide of the AGI-Physics talk).
Peak height = cost of verification; the sea of agentic AI rises and floods the cheap-to-verify lowlands first."""
import math
from common import *

W, H = 1600, 900
BASE = 868
Y_NOW = 612
Y_NEXT = 512
PAST = [756, 690]

# (x, height above base, width, label, verifier, label_dy)
PEAKS = [
    (120, 96, 46, None, None, 0),
    (262, 160, 50, "Mathematics", "proof checker", 0),
    (380, 118, 40, None, None, 0),
    (500, 190, 44, "theory", "formal proof", 0),
    (650, 300, 48, "computation", "simulation", 0),
    (818, 418, 52, "experiment", "Nature", 0),
    (930, 300, 40, None, None, 0),
    (1056, 540, 60, "Chemistry", "synthesis and assay", 0),
    (1186, 430, 44, None, None, 0),
    (1336, 652, 66, "Biology", "cells and organisms", 0),
    (1470, 500, 50, None, None, 0),
    (1560, 330, 50, None, None, 0),
]


def height(x):
    s = 0.0
    for px, ph, pw, *_ in PEAKS:
        g = ph * math.exp(-((x - px) / pw) ** 2 / 2)
        s = max(s, g) + 0.18 * min(s, g)      # soft union of the bumps, valleys stay low
    detail = 1 + 0.012 * math.sin(x / 7.3) + 0.006 * math.sin(x / 3.1 + 2)
    return max(0.0, s * detail + 18)


def build(title=False):
    xs = list(range(0, W + 1, 3))
    ridge = [(x, BASE - height(x)) for x in xs]
    land = poly(ridge + [(W, H), (0, H)])
    o = ["<defs>", hatch_pattern("lh", color="#CBBFA6", spacing=5, width=0.6),
         f'<clipPath id="landclip"><polygon points="{land}"/></clipPath>', "</defs>"]
    o.append(f'<polygon points="{land}" fill="{LAND}"/>')
    o.append(f'<polygon points="{land}" fill="url(#lh)"/>')
    o.append(f'<polyline points="{poly(ridge)}" fill="none" stroke="{INK}" stroke-width="1.6"/>')

    # the sea (translucent so the drowned hills show through, as on the talk slide)
    surf = surface(0, W, Y_NOW, amp=2.5, period=80)
    o.append(f'<polygon points="{poly(surf + [(W, H), (0, H)])}" fill="#C9DAEC" opacity="0.78"/>')
    for y in PAST:
        o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{LIGHT}" stroke-width="1" opacity="0.8"/>')
    o.append(text(W - 24, PAST[1] - 8, "earlier tides", 20, MID, anchor="end", style="italic"))
    o.append(f'<line x1="0" y1="{Y_NOW}" x2="{W}" y2="{Y_NOW}" stroke="{MID}" stroke-width="2.4"/>')
    o.append(text(W - 24, Y_NOW - 10, "now", 24, MID, anchor="end", style="italic", weight="bold"))
    o.append(f'<line x1="0" y1="{Y_NEXT}" x2="{W}" y2="{Y_NEXT}" stroke="{RED}" stroke-width="2" '
             f'stroke-dasharray="12 8"/>')
    o.append(text(24, Y_NEXT - 10, "next?", 24, RED, style="italic", weight="bold"))

    # waves rolling in on the surface
    o.append(breaker("c1", 18, Y_NOW + 1, 110, 52, seed=21, spray=False, opacity=0.8))
    o.append(breaker("c2", 120, Y_NOW + 1, 170, 84, seed=22, spray=False, opacity=0.9))
    o.append(breaker("c3", 290, Y_NOW + 1, 240, 126, seed=23))

    # peak labels: name above the summit, verifier beneath in italic
    for px, ph, pw, label, ver, dy in PEAKS:
        if not label:
            continue
        top = min(BASE - height(x) for x in range(px - pw, px + pw, 2))
        sub = label in ("theory", "computation", "experiment")
        y = top - 44 + dy if top < Y_NOW else Y_NOW + 36
        o.append(text(px, y, label, 24 if sub else 30, INK, anchor="middle", style="italic" if sub else "normal"))
        o.append(text(px, y + 24, ver, 18, SOFT, anchor="middle", style="italic"))
    # bracket the three physics peaks
    xl, xr = 452, 870
    yb = BASE - height(818) - 120
    o.append(f'<path d="M {xl},{yb + 10} L {xl},{yb} L {xr},{yb} L {xr},{yb + 10}" fill="none" '
             f'stroke="{INK}" stroke-width="1.2"/>')
    o.append(text((xl + xr) / 2, yb - 12, "Physics", 30, INK, anchor="middle"))
    if title:
        o.append(text(48, 96, "The tide is rising", 50, INK))
        o.append(text(48, 140, "Height of each peak: how slowly its answers can be checked", 24, SOFT, style="italic"))
    return svg(W, H, "\n".join(o))


if __name__ == "__main__":
    open("v3_landscape.svg", "w").write(build())
    open("v3_landscape_titled.svg", "w").write(build(title=True))
