"""One-page key-idea slide (Chinese), 1920x1080, built around the rising-tide strata figure."""
from common import *
import v1_strata

W, H = 1920, 1080
ZH_SERIF = "'Songti SC', 'STSong', serif"
ZH_SANS = "'PingFang SC', 'Heiti SC', sans-serif"


def t(x, y, s, size, fill=INK, **kw):
    kw.setdefault("family", ZH_SERIF)
    return text(x, y, s, size, fill, **kw)


def build():
    o = []
    # header
    o.append(t(96, 104, "工业化发现新物理　·　Industrializing the Discovery of New Physics", 22, SOFT,
               family=ZH_SANS, extra='letter-spacing="1"'))
    o.append(t(96, 186, "AI 改变一门科学的速度，取决于验证一个结果的成本", 54, INK, weight="bold"))
    o.append(t(96, 248, "像潮水一样，AI 先漫过验证最快、最便宜的学科，再一层层往上涨", 28, SOFT))

    # key image
    L = dict(v1_strata.ZH, up="越往上越慢越贵")
    fig = v1_strata.build(L=L, inner=True, fs=1.45)
    s = 0.85
    o.append(f'<g transform="translate(0,{H - 900 * s}) scale({s})">{fig}</g>')

    # right column: three steps
    x0, y = 1390, 380
    items = [
        ("数学先行", ["证明检查器验证又快又准，", "全部发生在比特世界。"]),
        ("物理更难", ["理论、计算、实验的验证越来越慢、", "越来越贵，最终的裁判是自然界。"]),
        ("我们要做", ["用新工具缩短已有闭环、开辟新闭环，", "让物理研究一块一块地工业化。"]),
    ]
    for k, (head, lines) in enumerate(items):
        o.append(f'<circle cx="{x0 + 18}" cy="{y - 12}" r="18" fill="{DEEP if k < 2 else RED}"/>')
        o.append(t(x0 + 18, y - 4, str(k + 1), 22, FOAM, anchor="middle", family=ZH_SANS, weight="bold"))
        o.append(t(x0 + 52, y, head, 32, INK, weight="bold"))
        for j, ln in enumerate(lines):
            o.append(t(x0 + 52, y + 50 + 38 * j, ln, 24, SOFT, family=ZH_SANS))
        y += 190
    # punchline
    o.append(f'<line x1="{x0}" y1="{y - 34}" x2="{W - 96}" y2="{y - 34}" stroke="{INK}" stroke-width="1" opacity="0.35"/>')
    o.append(t(x0, y + 28, "降低验证成本，", 40, DEEP, weight="bold"))
    o.append(t(x0, y + 84, "就是抬高潮水的水位。", 40, DEEP, weight="bold"))
    return svg(W, H, "\n".join(o))


if __name__ == "__main__":
    open("slide_key_detailed.svg", "w").write(build())
