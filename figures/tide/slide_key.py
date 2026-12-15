"""One-page key-idea slide (Chinese), 1920x1080.
Water level = intelligence of the models; height of each stratum = cost of verifying a result there."""
from common import *

W, H = 1920, 1080
ZS = "'Songti SC', 'STSong', serif"
ZH = "'PingFang SC', 'Heiti SC', sans-serif"

Y_NOW, Y_NEXT, Y_PAST = 712, 600, 880
X_R = 1500                       # right face of the cliff
# strata bottom -> top: (name, verifier, y_bottom, y_top, cliff x at bottom, x at top, fill)
BANDS = [
    ("数学",     "证明检查器",   H,   820, 1040, 1062, LAND2),
    ("物质科学", "模拟与实验",   820, 520, 1062, 1100, LAND),
    ("生命科学", "细胞与生物体", 520, 330, 1100, 1128, LAND2),
]


def t(x, y, s, size, fill=INK, family=ZS, **kw):
    return text(x, y, s, size, fill, family=family, **kw)


def cliff():
    o = []
    edge = []
    for name, ver, yb, yt, xb, xt, fill in BANDS:
        edge += [(xb, yb), (xt, yt)]
    top = BANDS[-1][3]
    summit = (f"C {1150},{top - 40} {1200},{top - 78} {1240},{top - 92} "
              f"C {1268},{top - 102} {1286},{top - 112} {1300},{top - 108} "
              f"C {1322},{top - 102} {1340},{top - 70} {1362},{top - 68} "
              f"C {1384},{top - 66} {1400},{top - 88} {1420},{top - 86} "
              f"C {1452},{top - 82} {1478},{top - 40} {X_R},{top - 22}")
    outline = "M " + " L ".join(f"{x},{y}" for x, y in edge) + " " + summit
    shape = outline + f" L {X_R},{H} Z"
    o.append(f'<clipPath id="cl"><path d="{shape}"/></clipPath>')
    o.append(f'<path d="{shape}" fill="{LAND}"/>')
    g = [f'<g clip-path="url(#cl)">']
    for i, (name, ver, yb, yt, xb, xt, fill) in enumerate(BANDS):
        y0 = yt if i < len(BANDS) - 1 else 0
        g.append(f'<rect x="0" y="{y0}" width="{W}" height="{yb - y0}" fill="{fill}"/>')
    g.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#hatch)"/>')
    for name, ver, yb, yt, xb, xt, fill in BANDS[:-1]:
        g.append(f'<line x1="0" y1="{yt}" x2="{W}" y2="{yt}" stroke="{INK}" stroke-width="1" opacity="0.55"/>')
    # the drowned part, seen through the water
    g.append(f'<rect x="0" y="{Y_NOW}" width="{W}" height="{H - Y_NOW}" fill="#8FB0CF" opacity="0.62"/>')
    g.append(f'<line x1="0" y1="{Y_PAST}" x2="{W}" y2="{Y_PAST}" stroke="{DEEP}" stroke-width="1.2" '
             f'stroke-dasharray="2 5" opacity="0.8"/>')
    g.append("</g>")
    o += g
    o.append(f'<path d="{outline} L {X_R},{H}" fill="none" stroke="{INK}" stroke-width="1.8"/>')

    def edge_x(y):
        for (x1, y1), (x2, y2) in zip(edge, edge[1:]):
            if y2 <= y <= y1:
                return x1 + (x2 - x1) * (y1 - y) / (y1 - y2)
        return edge[0][0]
    return o, edge, edge_x


def build():
    o = ["<defs>", hatch_pattern("hatch", spacing=6, width=0.7),
         f'<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{MID}"/><stop offset="1" stop-color="{DEEP}"/></linearGradient>',
         "</defs>"]

    # ---- header ----
    o.append(t(96, 100, "工业化发现新物理", 24, SOFT, family=ZH, extra='letter-spacing="4"'))
    o.append(t(96, 178, "AI 改变一门科学的速度，取决于验证的成本", 60, INK, weight="bold"))

    # ---- cliff ----
    c, edge, edge_x = cliff()
    o += c

    # ---- sea ----
    xe = edge_x(Y_NOW)
    surf = surface(0, xe, Y_NOW, amp=3, period=70)
    below = [(x, y) for x, y in edge if y > Y_NOW][::-1]
    o.append(f'<polygon points="{poly(surf + [(xe, Y_NOW)] + below + [(0, H)])}" fill="url(#sea)"/>')
    o.append(f'<line x1="0" y1="{Y_PAST}" x2="{edge_x(Y_PAST)}" y2="{Y_PAST}" stroke="{PALE}" '
             f'stroke-width="1.2" stroke-dasharray="2 5" opacity="0.8"/>')
    o.append(f'<line x1="{xe}" y1="{Y_NOW}" x2="{X_R}" y2="{Y_NOW}" stroke="{MID}" stroke-width="2.6"/>')
    o.append(f'<line x1="0" y1="{Y_NEXT}" x2="{X_R}" y2="{Y_NEXT}" stroke="{RED}" stroke-width="2.2" '
             f'stroke-dasharray="14 9"/>')

    # wave after wave, each one higher
    o.append(breaker("w1", 250, Y_NOW + 2, 220, 104, seed=2, spray=False, opacity=0.55))
    o.append(breaker("w2", 440, Y_NOW + 2, 300, 168, seed=4, spray=False, opacity=0.78))
    o.append(breaker("w3", 700, Y_NOW + 2, 400, 268, seed=7))

    # ---- left axis: the water level is the intelligence of the models ----
    ax = 104
    o.append(f'<line x1="{ax}" y1="{Y_PAST + 60}" x2="{ax}" y2="{Y_NEXT - 112}" stroke="{MID}" stroke-width="2"/>'
             f'<path d="M {ax - 8},{Y_NEXT - 100} L {ax},{Y_NEXT - 124} L {ax + 8},{Y_NEXT - 100} Z" fill="{MID}"/>')
    o.append(t(ax - 8, Y_NEXT - 146, "水位：模型的智能", 34, MID, weight="bold"))
    o.append(t(ax + 22, Y_NEXT - 14, "下一步？", 28, RED, weight="bold"))
    o.append(t(ax + 22, Y_NOW - 14, "现在", 28, MID, weight="bold"))
    o.append(t(ax + 22, Y_PAST - 14, "过去", 28, PALE))

    # ---- strata labels ----
    for name, ver, yb, yt, xb, xt, fill in BANDS:
        ym = (min(yb, H - 40) + yt) / 2
        o.append(t((xt + X_R) / 2 + 10, ym + 16, name, 46, INK, anchor="middle"))

    # ---- right axis: the height is the cost of verification ----
    rx = X_R + 50
    o.append(f'<line x1="{rx}" y1="{H - 40}" x2="{rx}" y2="{BANDS[-1][3] - 40}" stroke="{SOFT}" stroke-width="2"/>'
             f'<path d="M {rx - 8},{BANDS[-1][3] - 28} L {rx},{BANDS[-1][3] - 52} L {rx + 8},{BANDS[-1][3] - 28} Z" '
             f'fill="{SOFT}"/>')
    o.append(t(rx - 8, BANDS[-1][3] - 74, "高度：验证的成本", 34, INK, weight="bold"))
    for name, ver, yb, yt, xb, xt, fill in BANDS:
        ym = (min(yb, H - 40) + yt) / 2
        o.append(t(rx + 30, ym + 12, ver, 32, SOFT, family=ZH))

    # ---- punchline, in the deep water ----
    o.append(t(96, 1006, "降低验证成本，等于让潮水提前到来", 44, FOAM, weight="bold"))
    return svg(W, H, "\n".join(o))


if __name__ == "__main__":
    open("slide_key.svg", "w").write(build())
