"""Version B: wave after wave (after Hokusai). Each wave of agentic AI crests one discipline higher;
Mount Fuji in the trough is Nature, the verifier that does not move."""
from common import *

W, H = 1600, 900
BASE = 800
LEVELS = [("Mathematics", 628, SOFT), ("Physics", 470, SOFT), ("Chemistry", 300, SOFT), ("Biology", 150, SOFT)]


def fuji(cx, base, h, w):
    top = base - h
    body = (f"M {cx - w / 2},{base} C {cx - w * .28},{base - h * .25} {cx - w * .12},{top + h * .1} {cx - w * .07},{top} "
            f"L {cx + w * .07},{top} C {cx + w * .12},{top + h * .1} {cx + w * .28},{base - h * .25} {cx + w / 2},{base} Z")
    snow = (f"M {cx - w * .07},{top} L {cx + w * .07},{top} C {cx + w * .095},{top + h * .07} {cx + w * .12},{top + h * .16} "
            f"{cx + w * .14},{top + h * .26} L {cx + w * .10},{top + h * .22} L {cx + w * .07},{top + h * .30} "
            f"L {cx + w * .03},{top + h * .21} L {cx - w * .01},{top + h * .31} L {cx - w * .05},{top + h * .2} "
            f"L {cx - w * .09},{top + h * .28} L {cx - w * .14},{top + h * .26} "
            f"C {cx - w * .12},{top + h * .16} {cx - w * .095},{top + h * .07} {cx - w * .07},{top} Z")
    return (f'<linearGradient id="fj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MID}"/>'
            f'<stop offset="1" stop-color="{PALE}"/></linearGradient>'
            f'<path d="{body}" fill="url(#fj)"/><path d="{snow}" fill="{FOAM}"/>')


def wave_for(top_y, x0, aspect, uid, seed, **kw):
    h = (BASE - top_y) / 1.03
    return breaker(uid, x0, BASE, h * aspect, h, seed=seed, **kw)


def build(title=False):
    o = ["<defs>",
         f'<linearGradient id="sea2" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{MID}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>',
         "</defs>"]
    # discipline levels, faint, across the sky
    for name, y, c in LEVELS:
        o.append(f'<line x1="40" y1="{y}" x2="{W - 40}" y2="{y}" stroke="{SOFT}" stroke-width="1" '
                 f'stroke-dasharray="2 6" opacity="0.7"/>')
        o.append(text(40, y - 10, name, 26, INK))
    # Nature, framed in the trough
    o.append(fuji(1222, BASE, 150, 380))
    o.append(text(1222, BASE - 150 - 14, "Nature", 24, DEEP, anchor="middle", style="italic"))
    # three waves: the next (giant), now, earlier
    o.append(wave_for(LEVELS[2][1], 20, 1.38, "next", 11))
    o.append(wave_for(LEVELS[1][1], 650, 1.45, "now", 12))
    o.append(wave_for(LEVELS[0][1], 1300, 1.5, "past", 13, opacity=0.85))
    # sea
    o.append(f'<rect x="0" y="{BASE}" width="{W}" height="{H - BASE}" fill="url(#sea2)"/>')
    for x, y, w_ in [(90, 840, 90), (380, 868, 120), (760, 836, 80), (1040, 872, 110), (1420, 846, 90)]:
        o.append(f'<path d="M {x},{y} q {w_ * .25},-14 {w_ * .5},0 q {w_ * .25},14 {w_ * .5},0" fill="none" '
                 f'stroke="{LIGHT}" stroke-width="2" stroke-linecap="round" opacity="0.8"/>')
    # wave tags
    o.append(text(1420, LEVELS[0][1] - 30, "earlier", 22, DEEP, style="italic"))
    o.append(text(820, LEVELS[1][1] - 24, "now", 24, MID, style="italic", weight="bold"))
    o.append(text(330, LEVELS[2][1] - 30, "next?", 26, RED, style="italic", weight="bold"))
    if title:
        o.append(text(W - 40, 72, "Wave after wave", 44, INK, anchor="end"))
    return svg(W, H, "\n".join(o))


if __name__ == "__main__":
    open("v2_waves.svg", "w").write(build())
    open("v2_waves_titled.svg", "w").write(build(title=True))
