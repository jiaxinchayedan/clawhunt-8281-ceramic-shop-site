#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按固定参数生成 02-inputs 素材与 03-reference/assets/catalog.js。

生成物（参数固定，重复运行逐字节一致）：
  02-inputs/catalog.csv                 24 个商品、48 个规格行
  02-inputs/images/P01.svg … P24.svg    24 张主图（器型取自商品名，釉色取首个规格）
  02-inputs/参考图-首页.svg              首页版式参考图
  02-inputs/参考图-商品详情.svg          商品详情版式参考图
  03-reference/assets/catalog.js        页面用 <script src> 直接加载的商品数据（含主图模板、品牌标记与主视觉图）

用法（在任意目录下）：python tools/gen_assets.py
"""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

TASK = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# 固定参数
# --------------------------------------------------------------------------

BRAND_NAME = "釉岸手作陶瓷"
BRAND_LINE = "泥火成器"
CATEGORIES = ["杯", "碗", "盘", "壶"]
FIELDS = ["product_id", "name", "category", "glaze", "price_cents"]
HERO = ("P07", "月白")  # 首页主视觉里的主推商品：饭碗 · 月白

# 品牌规范（与 01-brief/需求原文.md 一致）：纸底、墨色、唯一强调色
C_PAPER = "#F2ECE3"
C_RAISED = "#F8F4EC"
C_INK = "#1B2433"
C_INK_SOFT = "#454E5E"
C_ACCENT = "#2B4FA8"
C_HAIRLINE = "#DCD3C2"
C_TILE = "#E9E1D3"  # 商品图的平涂底色
FONT = "system-ui, -apple-system, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif"
SEAL_FONT = "'Songti SC', 'STSong', 'SimSun', 'Noto Serif CJK SC', 'Source Han Serif SC', serif"

# 釉色：名称 -> (主色, 暗部, 亮部, 是否有芝麻斑点)
GLAZES = {
    "月白": ("#E4EAEC", "#B4C2C9", "#FBFCFD", False),
    "天青": ("#8DB6C2", "#57828F", "#CBE2E8", False),
    "粉青": ("#A6CAB6", "#719E88", "#D8EBE0", False),
    "霁红": ("#A5302A", "#701A17", "#D67066", False),
    "乌金": ("#2F2B29", "#141211", "#625B57", False),
    "茶叶末": ("#6C6B3B", "#454424", "#9B9962", False),
    "窑变": ("#4E5E8B", "#2A3455", "#97A8CE", False),
    "米黄": ("#E5D2A7", "#BBA272", "#F7EED6", False),
    "芝麻釉": ("#D8CCB7", "#A99A80", "#F1E9DA", True),
    "铁锈": ("#98492A", "#672C12", "#CC8050", False),
    "柿红": ("#C6542B", "#8F3517", "#E88E66", False),
    "灰青": ("#99A29D", "#6C756F", "#CAD2CE", False),
}

# 器物描边：比釉色暗部再深一档（向深褐靠 35%），浅釉色在平涂底上也能看清轮廓，又不是黑边
EDGE_BASE = "#2A2118"


def mix_hex(a: str, b: str, t: float) -> str:
    """两种 #RRGGBB 颜色按比例 t 混合。"""
    parts = []
    for i in (1, 3, 5):
        x, y = int(a[i:i + 2], 16), int(b[i:i + 2], 16)
        parts.append(round(x + (y - x) * t))
    return "#%02X%02X%02X" % tuple(parts)


GLAZE_EDGE = {name: mix_hex(values[1], EDGE_BASE, 0.35) for name, values in GLAZES.items()}

# 商品：product_id, 名称, 分类, [(釉色, price_cents), ...]
# price_cents 为 0 表示该规格已售罄（见 01-brief/需求原文.md 第二轮补充）。
PRODUCTS = [
    ("P01", "手捏马克杯", "杯", [("天青", 12600), ("月白", 12600)]),
    ("P02", "拉坯茶杯", "杯", [("粉青", 9700), ("芝麻釉", 9700)]),
    ("P03", "高足品茗杯", "杯", [("乌金", 8600), ("窑变", 9200)]),
    ("P04", "咖啡拿铁杯", "杯", [("霁红", 13600), ("米黄", 0)]),
    ("P05", "直筒水杯", "杯", [("茶叶末", 7600), ("天青", 7600)]),
    ("P06", "敞口茶盏", "杯", [("铁锈", 6700), ("灰青", 6700)]),
    ("P07", "饭碗", "碗", [("月白", 8600), ("粉青", 8600)]),
    ("P08", "汤碗", "碗", [("米黄", 12700), ("窑变", 13400)]),
    ("P09", "面碗", "碗", [("灰青", 15600), ("柿红", 0)]),
    ("P10", "斗笠碗", "碗", [("天青", 11700), ("乌金", 11700)]),
    ("P11", "粥碗", "碗", [("芝麻釉", 7600), ("月白", 7600)]),
    ("P12", "沙拉大碗", "碗", [("茶叶末", 19600), ("霁红", 20300)]),
    ("P13", "餐盘", "盘", [("米黄", 9600), ("灰青", 9600)]),
    ("P14", "点心盘", "盘", [("粉青", 6700), ("柿红", 6700)]),
    ("P15", "鱼盘", "盘", [("乌金", 25600), ("铁锈", 0)]),
    ("P16", "深盘", "盘", [("窑变", 14700), ("天青", 14700)]),
    ("P17", "茶托", "盘", [("芝麻釉", 3700), ("茶叶末", 3700)]),
    ("P18", "寿司长盘", "盘", [("霁红", 16700), ("月白", 16700)]),
    ("P19", "茶壶", "壶", [("铁锈", 39700), ("天青", 39700)]),
    ("P20", "咖啡手冲壶", "壶", [("乌金", 32600), ("灰青", 32600)]),
    ("P21", "酒壶", "壶", [("窑变", 28700), ("柿红", 28700)]),
    ("P22", "酱油壶", "壶", [("霁红", 19700), ("粉青", 0)]),
    ("P23", "花器", "壶", [("月白", 23600), ("茶叶末", 23600)]),
    ("P24", "茶叶罐", "壶", [("芝麻釉", 26700), ("米黄", 26700)]),
]

# 画布与器物绘制参数
CANVAS = 320
CX = 160
K = 0.16          # 口沿椭圆的短轴 / 长轴
CLAY = "#C9A57E"  # 露胎圈足的颜色


# --------------------------------------------------------------------------
# 小工具
# --------------------------------------------------------------------------

def num(v: float) -> str:
    s = f"{v:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    return "0" if s == "-0" else s


def j(o) -> str:
    return json.dumps(o, ensure_ascii=False)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def yuan(cents: int) -> str:
    return "¥%d.%02d" % (cents // 100, cents % 100)


def catmull(pts):
    """点列 -> Catmull-Rom 样条的三次贝塞尔指令（不含起始 M）。"""
    out = []
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[i + 2] if i + 2 < n else pts[i + 1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out.append("C" + " ".join(f"{num(x)},{num(y)}" for x, y in (c1, c2, p2)))
    return "".join(out)


def speckle_group() -> str:
    """芝麻釉的斑点：固定种子的线性同余序列，保证可复现。"""
    seed = 20261223
    dots = []
    for _ in range(36):
        seed = (seed * 1103515245 + 12345) % (1 << 31)
        x = 56 + (seed % 20801) / 100.0
        seed = (seed * 1103515245 + 12345) % (1 << 31)
        y = 96 + (seed % 16401) / 100.0
        seed = (seed * 1103515245 + 12345) % (1 << 31)
        r = 1.0 + (seed % 14) / 10.0
        dots.append(f'<circle cx="{num(x)}" cy="{num(y)}" r="{num(r)}"/>')
    return '<g fill="%SHADE%" fill-opacity="0.6">' + "".join(dots) + "</g>"


SPECKLE_GROUP = speckle_group()


# --------------------------------------------------------------------------
# 器物绘制：旋转体轮廓 + 把手 / 壶嘴 / 盖
# 光从左上来：左侧受光、右下背光，投影落向右下。
# --------------------------------------------------------------------------

class Drawing:
    """一件器物的 SVG 片段。模板里用 %BODY% %SHADE% %LIGHT% %SPECKLE% 占位。"""

    def __init__(self, uid: str, dark: bool = False, scale: float = 1.12):
        self.uid = uid
        self.dark = dark  # 深色底（主视觉）：投影用黑色
        self.scale = scale
        self.defs = []
        self.back = []
        self.body = []
        self.base_y = 0.0
        self.base_w = 0.0
        self.base_k = K
        self.wmax = 0.0

    def filters(self) -> str:
        u = self.uid
        return (
            f'<filter id="{u}-f1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7"/></filter>'
            f'<filter id="{u}-f2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.4"/></filter>'
            f'<filter id="{u}-f3" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="1.1"/></filter>'
        )

    def gradients(self) -> str:
        u = self.uid
        return (
            # 器身：左亮右暗
            f'<linearGradient id="{u}-g" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="%SHADE%"/><stop offset="0.2" stop-color="%BODY%"/>'
            '<stop offset="0.42" stop-color="%LIGHT%"/><stop offset="0.72" stop-color="%BODY%"/>'
            '<stop offset="1" stop-color="%SHADE%"/></linearGradient>'
            # 器身：上亮下沉
            f'<linearGradient id="{u}-v" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%LIGHT%" stop-opacity="0.28"/>'
            '<stop offset="0.5" stop-color="%BODY%" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#1F1712" stop-opacity="0.3"/></linearGradient>'
            # 口沿：受光
            f'<linearGradient id="{u}-lip" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="%BODY%"/><stop offset="0.35" stop-color="%LIGHT%"/>'
            '<stop offset="1" stop-color="%BODY%"/></linearGradient>'
            # 内壁：后壁背光
            f'<linearGradient id="{u}-in" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#1F1712" stop-opacity="0.55"/>'
            '<stop offset="0.55" stop-color="%SHADE%" stop-opacity="0.9"/>'
            '<stop offset="1" stop-color="%BODY%"/></linearGradient>'
        )

    def lathe(self, profile, k=K, top="dark", tag="", foot=False, highlight=True, lip=3.2):
        """旋转体。profile 为 [(半宽, y), ...]，自上而下。"""
        uid = self.uid + tag
        left = [(CX - w, y) for w, y in profile]
        right = [(CX + w, y) for w, y in reversed(profile)]
        w0, y0 = profile[0]
        wn, yn = profile[-1]
        d = (
            f"M{num(left[0][0])},{num(left[0][1])}" + catmull(left)
            + f"A{num(wn)},{num(wn * k)} 0 0 0 {num(right[0][0])},{num(right[0][1])}"
            + catmull(right)
            + f"A{num(w0)},{num(w0 * k)} 0 0 0 {num(left[0][0])},{num(left[0][1])}Z"
        )
        self.defs.append(f'<path id="{uid}-b" d="{d}"/>')
        self.defs.append(f'<clipPath id="{uid}-c"><use href="#{uid}-b"/></clipPath>')
        self.body.append(f'<use href="#{uid}-b" fill="url(#{self.uid}-g)"/>')
        self.body.append(f'<use href="#{uid}-b" fill="url(#{self.uid}-v)"/>')
        inner = [f'<g clip-path="url(#{uid}-c)">']
        if tag == "":
            inner.append("%SPECKLE%")
        if highlight:
            inner.append(self._highlight(profile))
            inner.append(self._bounce(profile))
        inner.append("</g>")
        self.body.append("".join(inner))
        # 轮廓描边：比釉色深一档的细线
        self.body.append(f'<use href="#{uid}-b" fill="none" stroke="%EDGE%" stroke-width="1.2" stroke-linejoin="round"/>')
        if foot:
            self.body.append(self._foot(wn, yn, k))
        if top == "dark":
            self.body.append(
                f'<ellipse cx="{CX}" cy="{num(y0)}" rx="{num(w0)}" ry="{num(w0 * k)}" fill="url(#{self.uid}-lip)"/>'
            )
            wi = max(w0 - lip, w0 * 0.6)
            self.body.append(
                f'<ellipse cx="{CX}" cy="{num(y0 + 0.5)}" rx="{num(wi)}" ry="{num(wi * k)}" fill="url(#{self.uid}-in)"/>'
            )
        elif top == "face":
            self.body.append(
                f'<ellipse cx="{CX}" cy="{num(y0)}" rx="{num(w0)}" ry="{num(w0 * k)}" fill="url(#{self.uid}-g)" stroke="%EDGE%" stroke-width="1.1"/>'
                f'<ellipse cx="{CX}" cy="{num(y0)}" rx="{num(w0)}" ry="{num(w0 * k)}" fill="url(#{self.uid}-v)"/>'
            )
        self.wmax = max(self.wmax, max(w for w, _ in profile))
        if tag == "":
            self.base_y, self.base_w, self.base_k = yn, wn, k

    @staticmethod
    def _w_at(profile, y):
        for (w1, y1), (w2, y2) in zip(profile, profile[1:]):
            if y1 <= y <= y2 and y2 > y1:
                return w1 + (w2 - w1) * (y - y1) / (y2 - y1)
        return profile[-1][0]

    def _streak(self, profile, x_frac, y_from, y_to, colour, opacity, width, filt):
        y_top, y_bot = profile[0][1], profile[-1][1]
        pts = []
        for i in range(5):
            y = y_top + (y_bot - y_top) * (y_from + (y_to - y_from) * i / 4)
            pts.append((CX - self._w_at(profile, y) * x_frac, y))
        return (
            f'<path d="M{num(pts[0][0])},{num(pts[0][1])}' + catmull(pts)
            + f'" fill="none" stroke="{colour}" stroke-opacity="{opacity}" stroke-width="{num(width)}" '
            f'stroke-linecap="round" filter="url(#{self.uid}-{filt})"/>'
        )

    def _highlight(self, profile) -> str:
        """釉面高光：左侧一条柔光带 + 肩部一小点亮斑。"""
        return (
            self._streak(profile, 0.56, 0.14, 0.6, "#FFFFFF", 0.55, 7, "f2")
            + self._streak(profile, 0.5, 0.07, 0.2, "#FFFFFF", 0.85, 2.6, "f3")
        )

    def _bounce(self, profile) -> str:
        """右缘的地面反光。"""
        return self._streak(profile, -0.93, 0.34, 0.86, "%LIGHT%", 0.4, 3, "f3")

    @staticmethod
    def _foot(wn, yn, k, h=7) -> str:
        ry = wn * k
        return (
            f'<path d="M{num(CX - wn)},{num(yn - h)}L{num(CX - wn)},{num(yn)}'
            f'A{num(wn)},{num(ry)} 0 0 0 {num(CX + wn)},{num(yn)}'
            f'L{num(CX + wn)},{num(yn - h)}'
            f'A{num(wn)},{num(ry)} 0 0 1 {num(CX - wn)},{num(yn - h)}Z" fill="{CLAY}"/>'
        )

    def handle(self, path: str, w: float) -> None:
        """把手：画在主体后面，接缝被主体遮住；外圈暗、芯部釉色、左上一道受光。"""
        self.back.append(
            f'<path d="{path}" fill="none" stroke="%EDGE%" stroke-width="{num(w)}" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="%BODY%" stroke-width="{num(w * 0.66)}" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="%LIGHT%" stroke-opacity="0.7" stroke-width="{num(w * 0.2)}" stroke-linecap="round"/>'
        )

    def spout(self, path: str) -> None:
        """壶嘴：一条收细的实心形状，画在主体后面。"""
        self.back.append(
            f'<path d="{path}" fill="url(#{self.uid}-g)" stroke="%EDGE%" stroke-width="1.1" stroke-linejoin="round"/>'
        )

    def shadows(self) -> str:
        """两层投影：落向右下的柔影 + 器底的接触影。"""
        rx = max(self.wmax * 1.02, self.base_w * 1.15)
        ry = max(self.base_w * self.base_k * 1.25, 9.0)
        if self.dark:
            cast, contact = ("#000000", 0.5), ("#000000", 0.7)
        else:
            cast, contact = ("#2A2118", 0.2), ("#1F1712", 0.42)
        return (
            f'<ellipse cx="{num(CX + self.wmax * 0.2)}" cy="{num(self.base_y + ry * 0.42)}" rx="{num(rx)}" ry="{num(ry)}" '
            f'fill="{cast[0]}" fill-opacity="{cast[1]}" filter="url(#{self.uid}-f1)"/>'
            f'<ellipse cx="{num(CX + 2)}" cy="{num(self.base_y + 1.5)}" rx="{num(self.base_w * 0.94)}" '
            f'ry="{num(max(self.base_w * self.base_k * 0.86, 3.0))}" fill="{contact[0]}" fill-opacity="{contact[1]}" '
            f'filter="url(#{self.uid}-f2)"/>'
        )

    def markup(self) -> str:
        # 器物整体略放大，让它在方形画布里更饱满；长盘已占满画布，不放大
        s = num(self.scale)
        return (
            f'<g transform="translate({CX} 176) scale({s}) translate({-CX} -176)">'
            + self.shadows() + "".join(self.back) + "".join(self.body)
            + "</g>"
        )


def sh_mug(d, w=56, h=128, taper=6, reach=46):
    y0 = 126
    yn = y0 + h
    d.handle(f"M{CX + w - 8},{y0 + 30}C{CX + w + reach},{y0 + 22} {CX + w + reach},{yn - 26} {CX + w - 10},{yn - 34}", 13)
    d.lathe([(w, y0), (w + 1, y0 + h * 0.5), (w - taper * 0.4, y0 + h * 0.9), (w - taper, yn)])


def sh_cup(d, w=52, h=90, foot_w=28, foot_h=10):
    y0 = 150
    yb = y0 + h
    d.lathe(
        [(w, y0), (w - 1, y0 + h * 0.4), (w - 8, yb - 24), (foot_w + 8, yb - 6), (foot_w, yb), (foot_w, yb + foot_h)],
        foot=True,
    )


def sh_tumbler(d, w=43, h=152):
    y0 = 102
    yn = y0 + h
    d.lathe([(w, y0), (w + 1, y0 + h * 0.55), (w - 1, yn - 16), (w - 4, yn - 4), (w - 7, yn)])


def sh_bowl(d, w=86, h=86, foot_w=38, foot_h=12, mid=84):
    yb = 258 - foot_h
    y0 = yb - h
    d.lathe(
        [(w, y0), (mid, y0 + h * 0.42), (foot_w + 22, yb - 16), (foot_w, yb), (foot_w, yb + foot_h)],
        foot=True,
    )


def sh_bowl_cone(d):
    d.lathe([(104, 150), (84, 180), (56, 214), (32, 238), (26, 244), (26, 254)], foot=True)


def sh_plate(d, rx=118, k=0.30, wall=14, well=0.72, ring=False):
    y0 = 200
    d.lathe([(rx, y0), (rx - 2, y0 + wall * 0.5), (rx * 0.8, y0 + wall)], k=k, top="face", highlight=False)
    fill = "none" if ring else f'url(#{d.uid}-v)'
    d.body.append(
        f'<ellipse cx="{CX}" cy="{num(y0 + 2)}" rx="{num(rx * well)}" ry="{num(rx * well * k)}" '
        f'fill="{fill}" stroke="%SHADE%" stroke-opacity="0.5" stroke-width="1.4"/>'
    )
    # 盘沿左上的受光弧
    ax, ay = rx * 0.93, rx * 0.93 * k
    d.body.append(
        f'<path d="M{num(CX - ax)},{num(y0)}A{num(ax)},{num(ay)} 0 0 1 {num(CX - ax * 0.5)},{num(y0 - ay * 0.87)}" '
        f'fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="2.4" stroke-linecap="round" filter="url(#{d.uid}-f3)"/>'
    )


def sh_teapot(d):
    d.spout(f"M{CX - 72},190C{CX - 100},186 {CX - 108},166 {CX - 128},148L{CX - 120},142C{CX - 98},154 {CX - 92},172 {CX - 70},208Z")
    d.handle(f"M{CX + 68},176C{CX + 122},170 {CX + 122},234 {CX + 64},232", 12)
    d.lathe([(46, 152), (70, 164), (84, 192), (80, 224), (62, 244), (42, 252), (36, 254)], foot=True)
    d.lathe([(18, 136), (36, 141), (44, 152)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<circle cx="{CX}" cy="131" r="7.5" fill="%SHADE%"/><circle cx="{CX - 2}" cy="129" r="2.4" fill="%LIGHT%" fill-opacity="0.8"/>')


def sh_kettle(d):
    d.spout(f"M{CX - 52},236C{CX - 86},234 {CX - 76},150 {CX - 120},124L{CX - 114},118C{CX - 66},140 {CX - 70},214 {CX - 46},218Z")
    d.handle(f"M{CX + 50},168C{CX + 104},160 {CX + 106},236 {CX + 52},238", 11)
    d.lathe([(36, 150), (46, 166), (58, 200), (60, 236), (54, 252), (48, 256)])
    d.lathe([(14, 141), (30, 144), (34, 150)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<circle cx="{CX}" cy="136" r="6.5" fill="%SHADE%"/><circle cx="{CX - 2}" cy="134" r="2" fill="%LIGHT%" fill-opacity="0.8"/>')


def sh_flagon(d):
    d.handle(f"M{CX + 28},148C{CX + 104},144 {CX + 104},208 {CX + 52},208", 9)
    d.lathe([(20, 90), (17, 116), (22, 138), (44, 170), (56, 206), (50, 238), (38, 252), (32, 256)], foot=True)
    d.body.append(f'<path d="M{CX - 18},91L{CX - 34},84L{CX - 14},100Z" fill="%SHADE%"/>')


def sh_pitcher(d):
    d.handle(f"M{CX + 32},150C{CX + 74},148 {CX + 74},208 {CX + 42},210", 10)
    d.lathe([(30, 126), (32, 152), (42, 186), (44, 222), (36, 240), (30, 246)])
    d.body.append(f'<path d="M{CX - 28},128L{CX - 46},120L{CX - 24},140Z" fill="%SHADE%"/>')


def sh_vase(d):
    d.lathe([(28, 90), (22, 116), (24, 146), (46, 180), (60, 214), (56, 244), (42, 256)])


def sh_jar(d):
    d.lathe([(50, 138), (52, 196), (50, 240), (44, 252)])
    d.lathe([(54, 110), (54, 130), (50, 138)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<ellipse cx="{CX}" cy="106" rx="11" ry="5" fill="%SHADE%"/>')


# 商品名关键词 -> 器型（按顺序取第一个命中的关键词）
SHAPES = [
    ("马克杯", lambda d: sh_mug(d)),
    ("拿铁杯", lambda d: sh_mug(d, w=48, h=136, taper=12, reach=42)),
    ("品茗杯", lambda d: sh_cup(d, w=48, h=70, foot_w=16, foot_h=26)),
    ("茶盏", lambda d: sh_cup(d, w=70, h=72, foot_w=26, foot_h=8)),
    ("茶杯", lambda d: sh_cup(d)),
    ("水杯", lambda d: sh_tumbler(d)),
    ("饭碗", lambda d: sh_bowl(d)),
    ("汤碗", lambda d: sh_bowl(d, w=78, h=100, mid=78)),
    ("面碗", lambda d: sh_bowl(d, w=102, h=78, mid=98)),
    ("斗笠碗", sh_bowl_cone),
    ("粥碗", lambda d: sh_bowl(d, w=68, h=70, foot_w=30, mid=66)),
    ("沙拉大碗", lambda d: sh_bowl(d, w=110, h=92, foot_w=46, mid=108)),
    ("餐盘", lambda d: sh_plate(d)),
    ("点心盘", lambda d: sh_plate(d, rx=88, wall=11, well=0.7)),
    ("鱼盘", lambda d: sh_plate(d, rx=140, k=0.19, wall=12, well=0.76)),
    ("寿司长盘", lambda d: sh_plate(d, rx=142, k=0.15, wall=11, well=0.8)),
    ("深盘", lambda d: sh_plate(d, wall=30, well=0.7)),
    ("茶托", lambda d: sh_plate(d, rx=78, k=0.28, wall=10, well=0.4, ring=True)),
    ("茶壶", sh_teapot),
    ("手冲壶", sh_kettle),
    ("酒壶", sh_flagon),
    ("酱油壶", sh_pitcher),
    ("花器", sh_vase),
    ("茶叶罐", sh_jar),
]


def shape_for(name: str):
    for key, fn in SHAPES:
        if key in name:
            return fn, (1.0 if key in ("鱼盘", "寿司长盘") else 1.12)
    raise KeyError(f"商品名未匹配到器型：{name}")


def render(tpl: str, glaze: str) -> str:
    body, shade, light, speckle = GLAZES[glaze]
    return (
        tpl.replace("%SPECKLE%", SPECKLE_GROUP if speckle else "")
        .replace("%BODY%", body)
        .replace("%SHADE%", shade)
        .replace("%LIGHT%", light)
        .replace("%EDGE%", GLAZE_EDGE[glaze])
    )


def vessel_svg(uid: str, name: str, ground: str, dark: bool = False) -> str:
    """一件器物的完整 SVG 模板（未替换釉色占位符）。"""
    fn, scale = shape_for(name)
    d = Drawing(uid, dark=dark, scale=scale)
    fn(d)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" '
        f'width="{CANVAS}" height="{CANVAS}">'
        "<defs>" + d.filters() + d.gradients() + "".join(d.defs) + "</defs>"
        f'<rect width="{CANVAS}" height="{CANVAS}" fill="{ground}"/>'
        + d.markup()
        + "</svg>\n"
    )


def nested(x, y, size, uid, name, glaze, ground=C_TILE, dark=False) -> str:
    """参考图里嵌一张小图（独立 id，避免同一文档内冲突）。"""
    tpl = vessel_svg(uid, name, ground, dark)
    tpl = tpl.replace("<svg ", f'<svg x="{x}" y="{y}" width="{size}" height="{size}" ', 1).replace(
        f'width="{CANVAS}" height="{CANVAS}">', ">", 1)
    return render(tpl, glaze)


def brand_mark() -> str:
    """品牌标记：一方陶艺印章，白文「釉岸」，右上角有一处崩口。"""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48">'
        f'<path d="M5.6 3.4h34.2c1.7 0 2.8 1 2.8 2.6v6l-2.2 1.6 2.2 1.6v26.4c0 1.6-1.1 2.6-2.8 2.6H5.6'
        f'c-1.7 0-2.6-1-2.6-2.6V6c0-1.6.9-2.6 2.6-2.6z" fill="{C_ACCENT}"/>'
        f'<rect x="7.4" y="6.8" width="33.2" height="34.4" rx="0.8" fill="none" stroke="{C_PAPER}" stroke-width="1.1"/>'
        f'<text x="24" y="21.4" text-anchor="middle" font-family="{SEAL_FONT}" font-size="15.2" font-weight="700" '
        f'fill="{C_PAPER}">釉</text>'
        f'<text x="24" y="38" text-anchor="middle" font-family="{SEAL_FONT}" font-size="15.2" font-weight="700" '
        f'fill="{C_PAPER}">岸</text>'
        "</svg>\n"
    )


# --------------------------------------------------------------------------
# 参考图
# --------------------------------------------------------------------------

def text(x, y, s, size=16, fill=C_INK, weight="400", anchor="start") -> str:
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'
    )


def price_label(variants) -> str:
    avail = [v["price_cents"] for v in variants if v["price_cents"] > 0]
    if not avail:
        return "已售罄"
    return yuan(min(avail)) + (" 起" if max(avail) > min(avail) else "")


def ref_header() -> str:
    mark = brand_mark().replace("<svg ", '<svg x="40" y="17" width="30" height="30" ', 1).replace(
        'width="48" height="48">', ">", 1)
    return (
        f'<rect width="1280" height="64" fill="{C_PAPER}"/>'
        f'<rect y="63" width="1280" height="1" fill="{C_HAIRLINE}"/>'
        + mark
        + text(82, 38, BRAND_NAME, 18, C_INK, "600")
        + text(1052, 38, "全部商品", 16, C_INK)
        + f'<rect x="1140" y="14" width="100" height="36" rx="4" fill="{C_ACCENT}"/>'
        + text(1190, 38, "购物车 0", 16, C_PAPER, "400", "middle")
    )


def ref_footer(y: int) -> str:
    return (
        f'<rect y="{y}" width="1280" height="1" fill="{C_HAIRLINE}"/>'
        + text(40, y + 36, f"{BRAND_NAME} · 演示站点，商品、价格与订单均为虚构", 14, C_INK_SOFT)
    )


def swatch_dot(cx, cy, r, glaze) -> str:
    body, shade, light, _ = GLAZES[glaze]
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{body}" stroke="{C_HAIRLINE}"/>'
        f'<circle cx="{num(cx - r * 0.3)}" cy="{num(cy - r * 0.3)}" r="{num(r * 0.42)}" fill="{light}" fill-opacity="0.85"/>'
    )


def ref_home(products) -> str:
    width, height = 1280, 1720
    hero_pid, hero_glaze = HERO
    hero = [p for p in products if p["product_id"] == hero_pid][0]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="{C_PAPER}"/>',
        # 主视觉带：墨色底、品牌语、主推商品大图
        f'<rect y="64" width="{width}" height="360" fill="{C_INK}"/>',
        text(80, 236, BRAND_LINE, 64, C_PAPER, "500"),
        text(82, 282, "小批量窑烧，每件釉色各异", 18, "#C7C0B2"),
        nested(790, 84, 320, "hero", hero["name"], hero_glaze, ground=C_INK, dark=True),
        ref_header(),
        # 工具行：标题、分类、件数
        text(40, 484, "全部商品", 22, C_INK, "600"),
    ]
    x = 170
    for i, cat in enumerate(["全部"] + CATEGORIES):
        label = cat + " " + str(len(products) if i == 0 else 6)
        active = i == 0
        out.append(text(x, 484, label, 16, C_INK if active else C_INK_SOFT, "600" if active else "400"))
        w = len(label) * 15
        if active:
            out.append(f'<rect x="{x}" y="494" width="{num(w)}" height="2" fill="{C_ACCENT}"/>')
        x += w + 36
    out.append(text(1240, 484, f"{len(products)} 件", 14, C_INK_SOFT, "400", "end"))
    # 商品网格 4 × 3
    for idx, p in enumerate(products[:12]):
        col, row = idx % 4, idx // 4
        x0 = 40 + col * 305
        y0 = 524 + row * 380
        uid = f"h{idx + 1:02d}"
        out.append(f'<clipPath id="{uid}-c"><rect x="{x0}" y="{y0}" width="285" height="285" rx="4"/></clipPath>')
        out.append(f'<g clip-path="url(#{uid}-c)">{nested(x0, y0, 285, uid, p["name"], p["variants"][0]["glaze"])}</g>')
        out.append(text(x0, y0 + 316, p["name"], 16, C_INK, "400"))
        out.append(text(x0 + 285, y0 + 316, price_label(p["variants"]), 16, C_INK, "600", "end"))
        cx = x0 + 6
        for v in p["variants"]:
            sold = v["price_cents"] == 0
            out.append(swatch_dot(cx, y0 + 338, 6, v["glaze"]) if not sold else
                       f'<circle cx="{cx}" cy="{y0 + 338}" r="6" fill="#CFC8BA" stroke="{C_HAIRLINE}"/>')
            label = v["glaze"] + (" 售罄" if sold else "")
            out.append(text(cx + 11, y0 + 342, label, 14, C_INK_SOFT))
            cx += 30 + len(label) * 14
    out.append(ref_footer(1660))
    out.append("</svg>\n")
    return "".join(out)


def ref_detail(product) -> str:
    width, height = 1280, 800
    v0, v1 = product["variants"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="{C_PAPER}"/>',
        ref_header(),
        text(40, 100, f"全部商品 / {product['category']} / {product['name']}", 14, C_INK_SOFT),
        f'<clipPath id="d01-c"><rect x="40" y="124" width="560" height="560" rx="4"/></clipPath>',
        f'<g clip-path="url(#d01-c)">{nested(40, 124, 560, "d01", product["name"], v0["glaze"])}</g>',
        text(640, 166, product["name"], 32, C_INK, "600"),
        text(640, 208, yuan(v0["price_cents"]), 24, C_INK, "600"),
        text(640, 242, "手工拉坯，小批量窑烧", 14, C_INK_SOFT),
        text(640, 296, "釉色", 14, C_INK_SOFT),
    ]
    for i, v in enumerate((v0, v1)):
        x0 = 640 + i * 204
        out.append(
            f'<rect x="{x0}" y="310" width="192" height="64" rx="4" fill="{C_RAISED}" '
            f'stroke="{C_ACCENT if i == 0 else C_HAIRLINE}" stroke-width="{2 if i == 0 else 1}"/>'
        )
        out.append(swatch_dot(x0 + 30, 342, 14, v["glaze"]))
        out.append(text(x0 + 56, 338, v["glaze"], 16, C_INK, "600"))
        out.append(text(x0 + 56, 358, yuan(v["price_cents"]), 14, C_INK_SOFT))
    out.append(f'<rect x="640" y="398" width="144" height="48" rx="4" fill="{C_RAISED}" stroke="{C_HAIRLINE}"/>')
    out.append(text(664, 429, "−", 18, C_INK, "400", "middle"))
    out.append(text(712, 429, "1", 16, C_INK, "400", "middle"))
    out.append(text(760, 429, "+", 18, C_INK, "400", "middle"))
    out.append(f'<rect x="800" y="398" width="220" height="48" rx="4" fill="{C_ACCENT}"/>')
    out.append(text(910, 429, "加入购物车", 16, C_PAPER, "400", "middle"))
    out.append(text(640, 490, "釉色与器形略有差异", 14, C_INK_SOFT))
    out.append(text(640, 536, "← 返回商品列表", 16, C_INK))
    out.append(ref_footer(744))
    out.append("</svg>\n")
    return "".join(out)


# --------------------------------------------------------------------------
# 数据与输出
# --------------------------------------------------------------------------

def catalog_rows():
    rows = []
    for pid, name, category, variants in PRODUCTS:
        for glaze, price in variants:
            rows.append({
                "product_id": pid,
                "name": name,
                "category": category,
                "glaze": glaze,
                "price_cents": price,
            })
    return rows


def csv_text(rows) -> str:
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def group_products(parsed):
    """把 CSV 行按商品聚合（保持 CSV 里的先后顺序）。"""
    products = []
    index = {}
    for row in parsed:
        pid = row["product_id"]
        if pid not in index:
            index[pid] = {
                "product_id": pid,
                "name": row["name"],
                "category": row["category"],
                "image": f"{pid}.svg",
                "variants": [],
            }
            products.append(index[pid])
        index[pid]["variants"].append({"glaze": row["glaze"], "price_cents": int(row["price_cents"])})
    return products


def catalog_js(parsed, products, hero_svg) -> str:
    lines = [
        "/* 由 tools/gen_assets.py 依据 02-inputs/catalog.csv 生成，请勿手改。 */",
        '(function (global) {',
        '  "use strict";',
        "",
        "  var GLAZES = {",
    ]
    glaze_entries = []
    for name, (body, shade, light, speckle) in GLAZES.items():
        glaze_entries.append("    " + j(name) + ": " + j({
            "body": body, "shade": shade, "light": light, "speckle": speckle, "edge": GLAZE_EDGE[name],
        }))
    lines.append(",\n".join(glaze_entries))
    lines += ["  };", "", "  var PRODUCTS = ["]
    blocks = []
    for p in products:
        speckled = any(GLAZES[v["glaze"]][3] for v in p["variants"])
        variants = ",\n".join(
            "        " + j({"glaze": v["glaze"], "price_cents": v["price_cents"], "sold_out": v["price_cents"] == 0})
            for v in p["variants"]
        )
        blocks.append(
            "    {\n"
            f'      "product_id": {j(p["product_id"])},\n'
            f'      "name": {j(p["name"])},\n'
            f'      "category": {j(p["category"])},\n'
            f'      "image": {j(p["image"])},\n'
            f'      "image_tpl": {j(p["image_tpl"])},\n'
            f'      "speckle": {j(SPECKLE_GROUP if speckled else "")},\n'
            '      "variants": [\n' + variants + "\n      ]\n    }"
        )
    lines.append(",\n".join(blocks))
    lines += ["  ];", "", "  var VARIANTS = ["]
    lines.append(",\n".join(
        "    " + j({
            "product_id": r["product_id"],
            "name": r["name"],
            "category": r["category"],
            "glaze": r["glaze"],
            "price_cents": int(r["price_cents"]),
        })
        for r in parsed
    ))
    lines += [
        "  ];",
        "",
        "  /* SVG 文本 -> data URI。 */",
        "  function dataUri(svg) {",
        '    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);',
        "  }",
        "",
        "  /* 用模板 + 釉色生成主图的 data URI（与 02-inputs/images/ 下的主图逐字节一致）。 */",
        "  function svgFor(product, glaze) {",
        '    var g = GLAZES[glaze] || { "body": "#999999", "shade": "#666666", "light": "#CCCCCC", "speckle": false, "edge": "#555555" };',
        '    var svg = product.image_tpl.split("%SPECKLE%").join(g.speckle ? product.speckle : "")',
        '      .split("%BODY%").join(g.body)',
        '      .split("%SHADE%").join(g.shade)',
        '      .split("%LIGHT%").join(g.light)',
        '      .split("%EDGE%").join(g.edge);',
        "    return dataUri(svg);",
        "  }",
        "",
        "  global.CATALOG = {",
        f"    brand: {j(BRAND_NAME)},",
        f"    brandLine: {j(BRAND_LINE)},",
        f"    categories: {j(CATEGORIES)},",
        "    glazes: GLAZES,",
        "    products: PRODUCTS,",
        "    variants: VARIANTS,",
        f"    mark: {j(brand_mark())},",
        f"    hero: {j({'product_id': HERO[0], 'glaze': HERO[1], 'svg': hero_svg})},",
        "    dataUri: dataUri,",
        "    svgFor: svgFor",
        "  };",
        "})(window);",
        "",
    ]
    return "\n".join(lines)


def render_all():
    """返回 {相对 task/ 的路径: 文件文本}。全部由固定参数推出，可复现。"""
    text = csv_text(catalog_rows())
    parsed = list(csv.DictReader(io.StringIO(text, newline="")))
    products = group_products(parsed)
    out = {"02-inputs/catalog.csv": text}
    for p in products:
        p["image_tpl"] = vessel_svg(p["product_id"].lower(), p["name"], C_TILE)
        out[f'02-inputs/images/{p["image"]}'] = render(p["image_tpl"], p["variants"][0]["glaze"])
    hero = [p for p in products if p["product_id"] == HERO[0]][0]
    hero_svg = render(vessel_svg("hero", hero["name"], C_INK, dark=True), HERO[1])
    out["02-inputs/参考图-首页.svg"] = ref_home(products)
    out["02-inputs/参考图-商品详情.svg"] = ref_detail(products[0])
    out["03-reference/assets/catalog.js"] = catalog_js(parsed, products, hero_svg)
    return out


def main() -> None:
    files = render_all()
    for rel, text in files.items():
        path = TASK / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(f"已生成 {len(files)} 个文件：")
    for rel in files:
        print(f"  {rel}")


if __name__ == "__main__":
    main()
