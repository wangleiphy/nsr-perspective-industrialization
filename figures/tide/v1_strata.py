"""Version A: the sciences as strata of a sea cliff; the tide of agentic AI rises from below."""
import sys
from common import *

W, H = 1600, 900
Y_NOW = 642          # today's sea level
Y_NEXT = 500         # the next tide
PAST = [806, 716]    # earlier tide marks

# bands bottom -> top: (name, sub-label, verifier, y_bottom, y_top, cliff x at bottom)
BANDS = [
    ("Mathematics", None, "proof checker", 900, 740, 812),
    ("Physics", "theory", "consistency, formal proof", 740, 652, 846),
    ("Physics", "computation", "simulation", 652, 566, 868),
    ("Physics", "experiment", "Nature", 566, 480, 890),
    ("Chemistry", None, "synthesis and assay", 480, 338, 924),
    ("Biology", None, "cells and organisms", 338, 196, 966),
]
X_R = 1262  # right edge of the cliff

EN = dict(names=["Mathematics", "theory", "computation", "experiment", "Chemistry", "Biology"], phys="Physics",
          ver=[b[2] for b in BANDS], earlier="earlier tides", now="now", next="next?", verifier="Verifier",
          up="slower and costlier going up", font=SERIF, it="italic")
ZH = dict(names=["数学", "理论", "计算", "实验", "化学", "生物"], phys="物理",
          ver=["证明检查器", "形式化证明", "数值模拟", "自然界", "合成与表征", "细胞与生物体"],
          earlier="过去的潮位", now="现在", next="下一步？", verifier="验证者",
          up="越往上，验证越慢、越贵", font="'Songti SC', 'STSong', serif", it="normal")


def build(title=False, L=EN, inner=False, fs=1.0):
    o = ["<defs>", hatch_pattern("hatch", spacing=6, width=0.7),
         f'<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{MID}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>',
         "</defs>"]

    # ---- the cliff (strata) ----
    for i, (name, sub, ver, yb, yt, xl) in enumerate(BANDS):
        slant = 14
        if i == len(BANDS) - 1:   # rounded summit on the top band
            d = (f"M {xl},{yb} L {xl + slant},{yt + 30} C {xl + 30},{yt - 20} {xl + 120},{yt - 70} {xl + 170},{yt - 62} "
                 f"C {xl + 210},{yt - 56} {xl + 230},{yt - 20} {xl + 262},{yt - 24} "
                 f"C {xl + 290},{yt - 28} {X_R - 10},{yt - 4} {X_R},{yt + 6} L {X_R},{yb} Z")
        else:
            d = f"M {xl},{yb} L {xl + slant},{yt} L {X_R},{yt} L {X_R},{yb} Z"
        fill = LAND if i % 2 == 0 else LAND2
        o.append(f'<path d="{d}" fill="{fill}"/><path d="{d}" fill="url(#hatch)"/>')
        dash = ' stroke-dasharray="5 5"' if (name == "Physics" and sub != "theory") else ""
        o.append(f'<line x1="{xl + slant}" y1="{yt}" x2="{X_R}" y2="{yt}" stroke="{INK}" stroke-width="1"{dash}/>'
                 if i < len(BANDS) - 1 else "")
    # cliff outline
    edge = []
    for i, (name, sub, ver, yb, yt, xl) in enumerate(BANDS):
        edge += [(xl, yb), (xl + 14, yt + (30 if i == len(BANDS) - 1 else 0))]
    def edge_x(y):
        for (x1, y1), (x2, y2) in zip(edge, edge[1:]):
            if y2 <= y <= y1:
                return x1 + (x2 - x1) * (y1 - y) / (y1 - y2 or 1)
        return edge[0][0]
    cliff_clip = "M " + " L ".join(f"{x},{y}" for x, y in edge) + f" L {X_R},140 L {X_R},{H} Z"
    o.insert(1, f'<clipPath id="cliff"><path d="{cliff_clip}"/></clipPath>')
    o.append(f'<polyline points="{poly(edge)}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<line x1="{X_R}" y1="160" x2="{X_R}" y2="860" stroke="{INK}" stroke-width="1"/>')

    # ---- the sea ----
    xe = edge_x(Y_NOW)
    surf = surface(0, xe, Y_NOW, amp=3, period=70)
    below = [(x, y) for x, y in edge if y > Y_NOW][::-1]
    o.append(f'<polygon points="{poly(surf + [(xe, Y_NOW)] + below + [(0, H)])}" fill="url(#sea)"/>')
    # flooded strata: the same water seen through the cliff
    o.append(f'<rect x="700" y="{Y_NOW}" width="{X_R - 700}" height="{H - Y_NOW}" fill="#8FB0CF" '
             f'opacity="0.62" clip-path="url(#cliff)"/>')
    # re-draw the cliff edge over the water so the face stays crisp
    o.append(f'<polyline points="{poly(edge)}" fill="none" stroke="{INK}" stroke-width="1.6"/>')

    # ---- tide marks ----
    for y in PAST:
        o.append(f'<line x1="0" y1="{y}" x2="{edge_x(y)}" y2="{y}" stroke="{PALE}" stroke-width="1.1" opacity="0.7"/>')
        o.append(f'<line x1="{edge_x(y)}" y1="{y}" x2="{X_R}" y2="{y}" stroke="{DEEP}" stroke-width="1" '
                 f'stroke-dasharray="2 4" opacity="0.8"/>')
    o.append(text(X_R - 12, PAST[1] - 8, L["earlier"], 19 * fs, DEEP, anchor="end", style=L["it"], family=L["font"]))
    o.append(f'<line x1="{edge_x(Y_NOW)}" y1="{Y_NOW}" x2="{X_R}" y2="{Y_NOW}" stroke="{MID}" stroke-width="2.4"/>')
    o.append(text(X_R - 12, Y_NOW - 10, L["now"], 22 * fs, MID, anchor="end", style=L["it"], weight="bold", family=L["font"]))
    o.append(f'<line x1="0" y1="{Y_NEXT}" x2="{X_R}" y2="{Y_NEXT}" stroke="{RED}" stroke-width="2" '
             f'stroke-dasharray="12 8"/>')
    o.append(text(112, Y_NEXT - 12, L["next"], 22 * fs, RED, anchor="start", style=L["it"], weight="bold", family=L["font"]))

    # ---- waves ----
    # wave after wave: earlier, smaller swells behind the breaker
    o.append(breaker("w1", 10, Y_NOW + 2, 190, 92, seed=2, spray=False, opacity=0.55))
    o.append(breaker("w2", 190, Y_NOW + 2, 270, 150, seed=4, spray=False, opacity=0.75))
    o.append(breaker("big", 452, Y_NOW + 2, 430, 262, seed=7))

    # ---- labels ----
    F, IT = L["font"], L["it"]
    for k, (name, sub, ver, yb, yt, xl) in enumerate(BANDS):
        ym = (yb + yt) / 2
        if sub:
            o.append(text(1010, ym + 4 + 6 * fs, L["names"][k], 22 * fs, INK, style=IT, family=F))
        else:
            o.append(text(1000, ym + 10, L["names"][k], 30 * fs, INK, anchor="start", family=F))
        o.append(text(1318, ym + 8, L["ver"][k], 21 * fs, SOFT, style=IT, family=F))
    # the physics group label and bracket
    o.append(text(986, (BANDS[1][3] + BANDS[3][4]) / 2 + 10, L["phys"], 30 * fs, INK, anchor="end", family=F))
    o.append(f'<path d="M 1002,734 L 996,734 L 996,486 L 1002,486" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    # verification cost arrow
    o.append(f'<line x1="1292" y1="850" x2="1292" y2="210" stroke="{SOFT}" stroke-width="1.6"/>'
             f'<path d="M 1285,222 L 1292,200 L 1299,222 Z" fill="{SOFT}"/>')
    o.append(text(1318, 172, L["verifier"], 24 * fs, INK, weight="bold", family=F))
    o.append(text(1318, 172 + 28 * fs, L["up"], 19 * fs, SOFT, style=IT, family=F))
    if title:
        o.append(text(64, 118, "The rising tide", 54, INK))
        o.append(text(64, 166, "Agentic AI reaches the sciences in order of verification cost", 26, SOFT,
                      style="italic"))
    return "\n".join(o) if inner else svg(W, H, "\n".join(o))


if __name__ == "__main__":
    open("v1_strata.svg", "w").write(build())
    open("v1_strata_titled.svg", "w").write(build(title=True))
    open("v1_strata_zh.svg", "w").write(build(L=ZH))
