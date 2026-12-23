#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按固定参数生成 02-inputs 素材与 03-reference/assets/catalog.js。

生成物（参数固定，重复运行逐字节一致）：
  02-inputs/catalog.csv                 24 个商品、48 个规格行
  02-inputs/images/P01.svg … P24.svg    24 张主图（器型取自商品名，釉色取首个规格）
  02-inputs/参考图-首页.svg              首页版式参考图
  02-inputs/参考图-商品详情.svg          商品详情版式参考图
  03-reference/assets/catalog.js        页面用 <script src> 直接加载的商品数据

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
CATEGORIES = ["杯", "碗", "盘", "壶"]
FIELDS = ["product_id", "name", "category", "glaze", "price_cents"]

# 品牌规范色（与 01-brief/需求原文.md 的品牌规范一致），仅参考图使用
C_PRIMARY = "#2F5D50"
C_ACCENT = "#B5522E"
C_BG = "#F7F3EC"
C_SURFACE = "#FFFFFF"
C_TEXT = "#2B2622"
C_MUTED = "#6B625A"
C_BORDER = "#E2D9CC"
FONT = "system-ui, 'Microsoft YaHei', sans-serif"

# 釉色：名称 -> (主色, 暗部, 亮部, 是否有芝麻斑点)
GLAZES = {
    "月白": ("#E4EAEC", "#B9C6CC", "#FBFCFD", False),
    "天青": ("#8DB6C2", "#5B8796", "#C6DEE5", False),
    "粉青": ("#A6CAB6", "#76A38D", "#D5E9DE", False),
    "霁红": ("#A5302A", "#761D19", "#D36A60", False),
    "乌金": ("#2F2B29", "#161413", "#5D5753", False),
    "茶叶末": ("#6C6B3B", "#484726", "#97955E", False),
    "窑变": ("#4E5E8B", "#2C3759", "#93A4CB", False),
    "米黄": ("#E5D2A7", "#BFA775", "#F6ECD3", False),
    "芝麻釉": ("#D8CCB7", "#AE9F85", "#F0E8D9", True),
    "铁锈": ("#98492A", "#6B2F14", "#C97C4C", False),
    "柿红": ("#C6542B", "#933819", "#E68B63", False),
    "灰青": ("#99A29D", "#707974", "#C7CFCB", False),
}

# 商品：product_id, 名称, 分类, [(釉色, price_cents), ...]
# price_cents 为 0 表示该规格已售罄（见 01-brief/需求原文.md 第二轮补充）。
PRODUCTS = [
    ("P01", "手捏马克杯", "杯", [("天青", 12800), ("月白", 12800)]),
    ("P02", "拉坯茶杯", "杯", [("粉青", 9800), ("芝麻釉", 9800)]),
    ("P03", "高足品茗杯", "杯", [("乌金", 8800), ("窑变", 9800)]),
    ("P04", "咖啡拿铁杯", "杯", [("霁红", 13800), ("米黄", 0)]),
    ("P05", "直筒水杯", "杯", [("茶叶末", 7800), ("天青", 7800)]),
    ("P06", "敞口茶盏", "杯", [("铁锈", 6800), ("灰青", 6800)]),
    ("P07", "饭碗", "碗", [("月白", 8800), ("粉青", 8800)]),
    ("P08", "汤碗", "碗", [("米黄", 12800), ("窑变", 13800)]),
    ("P09", "面碗", "碗", [("灰青", 15800), ("柿红", 0)]),
    ("P10", "斗笠碗", "碗", [("天青", 11800), ("乌金", 11800)]),
    ("P11", "粥碗", "碗", [("芝麻釉", 7800), ("月白", 7800)]),
    ("P12", "沙拉大碗", "碗", [("茶叶末", 19800), ("霁红", 20800)]),
    ("P13", "餐盘", "盘", [("米黄", 9800), ("灰青", 9800)]),
    ("P14", "点心盘", "盘", [("粉青", 6800), ("柿红", 6800)]),
    ("P15", "鱼盘", "盘", [("乌金", 25800), ("铁锈", 0)]),
    ("P16", "深盘", "盘", [("窑变", 14800), ("天青", 14800)]),
    ("P17", "茶托", "盘", [("芝麻釉", 3800), ("茶叶末", 3800)]),
    ("P18", "寿司长盘", "盘", [("霁红", 16800), ("月白", 16800)]),
    ("P19", "茶壶", "壶", [("铁锈", 39800), ("天青", 39800)]),
    ("P20", "咖啡手冲壶", "壶", [("乌金", 32800), ("灰青", 32800)]),
    ("P21", "酒壶", "壶", [("窑变", 28800), ("柿红", 28800)]),
    ("P22", "酱油壶", "壶", [("霁红", 19800), ("粉青", 0)]),
    ("P23", "花器", "壶", [("月白", 23800), ("茶叶末", 23800)]),
    ("P24", "茶叶罐", "壶", [("芝麻釉", 26800), ("米黄", 26800)]),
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
# --------------------------------------------------------------------------

class Drawing:
    """一件器物的 SVG 片段。模板里用 %BODY% %SHADE% %LIGHT% %SPECKLE% 占位。"""

    def __init__(self, uid: str):
        self.uid = uid
        self.defs = []
        self.back = []
        self.body = []
        self.base_y = 0.0
        self.base_w = 0.0
        self.base_k = K
        self.wmax = 0.0

    def gradients(self) -> str:
        u = self.uid
        return (
            f'<linearGradient id="{u}-g" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="%SHADE%"/><stop offset="0.28" stop-color="%LIGHT%"/>'
            '<stop offset="0.66" stop-color="%BODY%"/><stop offset="1" stop-color="%SHADE%"/></linearGradient>'
            f'<linearGradient id="{u}-v" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%LIGHT%" stop-opacity="0.35"/>'
            '<stop offset="0.45" stop-color="%BODY%" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#1F1712" stop-opacity="0.28"/></linearGradient>'
            f'<linearGradient id="{u}-in" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%SHADE%"/><stop offset="1" stop-color="%BODY%"/></linearGradient>'
        )

    def lathe(self, profile, k=K, top="dark", tag="", foot=False, highlight=True):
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
        inner.append("</g>")
        self.body.append("".join(inner))
        if foot:
            self.body.append(self._foot(wn, yn, k))
        if top == "dark":
            self.body.append(
                f'<ellipse cx="{CX}" cy="{num(y0)}" rx="{num(w0)}" ry="{num(w0 * k)}" '
                f'fill="url(#{self.uid}-in)" stroke="%LIGHT%" stroke-width="2"/>'
            )
        elif top == "face":
            self.body.append(
                f'<ellipse cx="{CX}" cy="{num(y0)}" rx="{num(w0)}" ry="{num(w0 * k)}" '
                f'fill="url(#{self.uid}-g)" stroke="%LIGHT%" stroke-width="2"/>'
            )
        self.wmax = max(self.wmax, max(w for w, _ in profile))
        if tag == "":
            self.base_y, self.base_w, self.base_k = yn, wn, k

    @staticmethod
    def _highlight(profile) -> str:
        y_top, y_bot = profile[0][1], profile[-1][1]

        def w_at(y):
            for (w1, y1), (w2, y2) in zip(profile, profile[1:]):
                if y1 <= y <= y2 and y2 > y1:
                    return w1 + (w2 - w1) * (y - y1) / (y2 - y1)
            return profile[-1][0]

        pts = []
        for i in range(5):
            y = y_top + (y_bot - y_top) * (0.16 + 0.42 * i / 4)
            pts.append((CX - w_at(y) * 0.62, y))
        return (
            f'<path d="M{num(pts[0][0])},{num(pts[0][1])}' + catmull(pts)
            + '" fill="none" stroke="#FFFFFF" stroke-opacity="0.4" stroke-width="5" stroke-linecap="round"/>'
        )

    @staticmethod
    def _foot(wn, yn, k, h=7) -> str:
        ry = wn * k
        return (
            f'<path d="M{num(CX - wn)},{num(yn - h)}L{num(CX - wn)},{num(yn)}'
            f'A{num(wn)},{num(ry)} 0 0 0 {num(CX + wn)},{num(yn)}'
            f'L{num(CX + wn)},{num(yn - h)}'
            f'A{num(wn)},{num(ry)} 0 0 1 {num(CX - wn)},{num(yn - h)}Z" fill="{CLAY}"/>'
        )

    def tube(self, path: str, w: float) -> None:
        """把手 / 壶嘴：画在主体后面，接缝被主体遮住。"""
        self.back.append(
            f'<path d="{path}" fill="none" stroke="%SHADE%" stroke-width="{num(w)}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{path}" fill="none" stroke="%BODY%" stroke-width="{num(w * 0.5)}" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def shadow(self) -> str:
        rx = max(self.wmax * 0.9, self.base_w * 1.12)
        ry = max(self.base_w * self.base_k * 1.35, 9.0)
        return (
            f'<ellipse cx="{CX}" cy="{num(self.base_y + ry * 0.25)}" rx="{num(rx)}" ry="{num(ry)}" '
            'fill="#3A2E24" fill-opacity="0.15"/>'
        )

    def markup(self) -> str:
        return self.shadow() + "".join(self.back) + "".join(self.body)


def sh_mug(d, w=58, h=128, taper=7, reach=46):
    y0 = 126
    yn = y0 + h
    d.tube(
        f"M{CX + w - 8},{y0 + 30}C{CX + w + reach},{y0 + 24} {CX + w + reach},{yn - 28} {CX + w - 10},{yn - 36}",
        14,
    )
    d.lathe([(w, y0), (w + 2, y0 + h * 0.5), (w - taper * 0.5, y0 + h * 0.88), (w - taper, yn)])


def sh_cup(d, w=54, h=92, foot_w=28, foot_h=10):
    y0 = 150
    yb = y0 + h
    d.lathe(
        [(w, y0), (w - 3, y0 + h * 0.45), (foot_w + 12, yb - 8), (foot_w, yb), (foot_w, yb + foot_h)],
        foot=True,
    )


def sh_tumbler(d, w=44, h=150):
    y0 = 104
    yn = y0 + h
    d.lathe([(w, y0), (w + 1, y0 + h * 0.55), (w - 2, yn - 12), (w - 4, yn)])


def sh_bowl(d, w=88, h=80, foot_w=36, foot_h=12):
    yb = 258 - foot_h
    y0 = yb - h
    d.lathe(
        [(w, y0), (w - 6, y0 + h * 0.45), (foot_w + 22, yb - 14), (foot_w, yb), (foot_w, yb + foot_h)],
        foot=True,
    )


def sh_bowl_cone(d):
    d.lathe([(104, 152), (72, 200), (36, 238), (28, 246), (28, 256)], foot=True)


def sh_plate(d, rx=118, k=0.30, wall=14, well=0.72, ring=False):
    y0 = 200
    d.lathe([(rx, y0), (rx - 2, y0 + wall * 0.5), (rx * 0.8, y0 + wall)], k=k, top="face", highlight=False)
    fill = "none" if ring else f'url(#{d.uid}-v)'
    d.body.append(
        f'<ellipse cx="{CX}" cy="{num(y0 + 2)}" rx="{num(rx * well)}" ry="{num(rx * well * k)}" '
        f'fill="{fill}" stroke="%SHADE%" stroke-opacity="0.55" stroke-width="1.5"/>'
    )


def sh_teapot(d):
    d.tube(f"M{CX - 76},196C{CX - 112},192 {CX - 110},158 {CX - 126},146", 15)
    d.tube(f"M{CX + 70},176C{CX + 124},172 {CX + 124},236 {CX + 66},234", 13)
    d.lathe([(50, 150), (76, 168), (86, 204), (72, 236), (48, 250), (40, 254)], foot=True)
    d.lathe([(20, 134), (40, 140), (46, 150)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<circle cx="{CX}" cy="129" r="8" fill="%SHADE%"/>')


def sh_kettle(d):
    d.tube(f"M{CX - 50},226C{CX - 92},226 {CX - 78},142 {CX - 116},128", 10)
    d.tube(f"M{CX + 52},168C{CX + 106},160 {CX + 108},238 {CX + 54},240", 12)
    d.lathe([(38, 152), (50, 170), (60, 214), (56, 246), (50, 254)])
    d.lathe([(14, 141), (30, 144), (34, 152)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<circle cx="{CX}" cy="136" r="7" fill="%SHADE%"/>')


def sh_flagon(d):
    d.tube(f"M{CX + 30},148C{CX + 106},144 {CX + 106},210 {CX + 54},210", 9)
    d.lathe([(22, 92), (19, 120), (26, 142), (50, 176), (58, 214), (48, 246), (36, 254)], foot=True)
    d.body.append(f'<path d="M{CX - 20},93L{CX - 34},86L{CX - 16},101Z" fill="%SHADE%"/>')


def sh_pitcher(d):
    d.tube(f"M{CX + 34},150C{CX + 74},148 {CX + 74},208 {CX + 44},210", 10)
    d.lathe([(32, 128), (34, 158), (46, 194), (44, 230), (34, 244)])
    d.body.append(f'<path d="M{CX - 30},130L{CX - 46},122L{CX - 26},142Z" fill="%SHADE%"/>')


def sh_vase(d):
    d.lathe([(30, 92), (23, 120), (26, 150), (52, 186), (64, 220), (56, 248), (40, 256)])


def sh_jar(d):
    d.lathe([(52, 140), (54, 200), (52, 244), (46, 254)])
    d.lathe([(56, 112), (56, 132), (52, 140)], top="face", tag="-lid", highlight=False)
    d.body.append(f'<ellipse cx="{CX}" cy="108" rx="11" ry="5" fill="%SHADE%"/>')


# 商品名关键词 -> 器型（按顺序取第一个命中的关键词）
SHAPES = [
    ("马克杯", lambda d: sh_mug(d)),
    ("拿铁杯", lambda d: sh_mug(d, w=50, h=140, taper=12, reach=44)),
    ("品茗杯", lambda d: sh_cup(d, w=50, h=84, foot_w=24, foot_h=18)),
    ("茶盏", lambda d: sh_cup(d, w=66, h=70, foot_w=26, foot_h=8)),
    ("茶杯", lambda d: sh_cup(d)),
    ("水杯", lambda d: sh_tumbler(d)),
    ("饭碗", lambda d: sh_bowl(d)),
    ("汤碗", lambda d: sh_bowl(d, w=80, h=96)),
    ("面碗", lambda d: sh_bowl(d, w=102, h=74)),
    ("斗笠碗", sh_bowl_cone),
    ("粥碗", lambda d: sh_bowl(d, w=70, h=66, foot_w=30)),
    ("沙拉大碗", lambda d: sh_bowl(d, w=110, h=88, foot_w=44)),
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
            return fn
    raise KeyError(f"商品名未匹配到器型：{name}")


def render(tpl: str, glaze: str) -> str:
    body, shade, light, speckle = GLAZES[glaze]
    return (
        tpl.replace("%SPECKLE%", SPECKLE_GROUP if speckle else "")
        .replace("%BODY%", body)
        .replace("%SHADE%", shade)
        .replace("%LIGHT%", light)
    )


def background(uid: str) -> str:
    return (
        f'<radialGradient id="{uid}-bg" cx="0.5" cy="0.4" r="0.75">'
        '<stop offset="0" stop-color="#FDFBF7"/><stop offset="1" stop-color="#EFE6D8"/></radialGradient>'
    )


def product_template(pid: str, name: str) -> str:
    """主图模板：未替换釉色占位符的 SVG 文本。"""
    uid = pid.lower()
    d = Drawing(uid)
    shape_for(name)(d)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS} {CANVAS}" '
        f'width="{CANVAS}" height="{CANVAS}">'
        "<defs>" + background(uid) + d.gradients() + "".join(d.defs) + "</defs>"
        f'<rect width="{CANVAS}" height="{CANVAS}" fill="url(#{uid}-bg)"/>'
        + d.markup()
        + "</svg>\n"
    )


def nested(x, y, size, uid, name, glaze) -> str:
    """参考图里嵌一张小图（独立 id，避免同一文档内冲突）。"""
    d = Drawing(uid)
    shape_for(name)(d)
    tpl = (
        f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 {CANVAS} {CANVAS}">'
        "<defs>" + background(uid) + d.gradients() + "".join(d.defs) + "</defs>"
        f'<rect width="{CANVAS}" height="{CANVAS}" fill="url(#{uid}-bg)"/>'
        + d.markup()
        + "</svg>"
    )
    return render(tpl, glaze)


# --------------------------------------------------------------------------
# 参考图
# --------------------------------------------------------------------------

def text(x, y, s, size=16, fill=C_TEXT, weight="400", anchor="start") -> str:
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
    return (
        f'<rect width="1280" height="64" fill="{C_SURFACE}"/>'
        f'<rect y="63" width="1280" height="1" fill="{C_BORDER}"/>'
        f'<circle cx="54" cy="32" r="13" fill="{C_PRIMARY}"/>'
        + text(78, 39, BRAND_NAME, 20, C_TEXT, "700")
        + text(1056, 38, "全部商品", 16, C_TEXT)
        + f'<rect x="1140" y="14" width="100" height="36" rx="8" fill="{C_PRIMARY}"/>'
        + text(1190, 38, "购物车 0", 16, C_SURFACE, "400", "middle")
    )


def ref_footer(y: int) -> str:
    return (
        f'<rect y="{y}" width="1280" height="1" fill="{C_BORDER}"/>'
        + text(40, y + 34, f"{BRAND_NAME} · 演示站点：商品、价格与订单均为虚构，不含真实交易。", 14, C_MUTED)
    )


def ref_home(products) -> str:
    width, height = 1280, 1560
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="{C_BG}"/>',
        ref_header(),
        text(40, 124, "全部商品", 32, C_TEXT, "700"),
        text(40, 160, "手作陶瓷器具 · 小批量窑烧 · 每件釉色略有差异", 16, C_MUTED),
    ]
    x = 40
    labels = ["全部 24"] + [f"{c} 6" for c in CATEGORIES]
    for i, label in enumerate(labels):
        w = 36 + len(label) * 15
        active = i == 0
        out.append(
            f'<rect x="{x}" y="184" width="{w}" height="40" rx="8" fill="{C_PRIMARY if active else "none"}" '
            f'stroke="{C_PRIMARY}"/>'
        )
        out.append(text(x + w / 2, 210, label, 16, C_SURFACE if active else C_PRIMARY, "400", "middle"))
        x += w + 10
    out.append(text(1240, 210, f"显示全部 {len(products)} 件商品（前 12 件示意）", 14, C_MUTED, "400", "end"))
    for idx, p in enumerate(products[:12]):
        col, row = idx % 4, idx // 4
        x0 = 40 + col * 305
        y0 = 244 + row * 418
        uid = f"h{idx + 1:02d}"
        out.append(f'<clipPath id="{uid}-c"><rect x="{x0}" y="{y0}" width="285" height="398" rx="12"/></clipPath>')
        out.append(f'<rect x="{x0}" y="{y0}" width="285" height="398" rx="12" fill="{C_SURFACE}"/>')
        out.append(f'<g clip-path="url(#{uid}-c)">{nested(x0, y0, 285, uid, p["name"], p["variants"][0]["glaze"])}</g>')
        out.append(f'<rect x="{x0}" y="{y0}" width="285" height="398" rx="12" fill="none" stroke="{C_BORDER}"/>')
        out.append(text(x0 + 20, y0 + 312, p["category"], 14, C_MUTED))
        out.append(text(x0 + 20, y0 + 338, p["name"], 16, C_TEXT, "700"))
        cx = x0 + 26
        for v in p["variants"]:
            body = GLAZES[v["glaze"]][0]
            out.append(f'<circle cx="{cx}" cy="{y0 + 357}" r="6" fill="{body}" stroke="{C_BORDER}"/>')
            label = v["glaze"] + (" 售罄" if v["price_cents"] == 0 else "")
            out.append(text(cx + 11, y0 + 361, label, 12, C_MUTED if v["price_cents"] == 0 else C_TEXT))
            cx += 30 + len(label) * 12
        out.append(text(x0 + 20, y0 + 386, price_label(p["variants"]), 16, C_ACCENT, "700"))
    out.append(ref_footer(1500))
    out.append("</svg>\n")
    return "".join(out)


def ref_detail(product) -> str:
    width, height = 1280, 780
    v0, v1 = product["variants"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<rect width="{width}" height="{height}" fill="{C_BG}"/>',
        ref_header(),
        text(40, 100, f"全部商品 / {product['category']} / {product['name']}", 14, C_MUTED),
        f'<rect x="40" y="124" width="520" height="520" rx="12" fill="{C_SURFACE}" stroke="{C_BORDER}"/>',
        nested(40, 124, 520, "d01", product["name"], v0["glaze"]),
        text(600, 160, product["category"], 14, C_MUTED),
        text(600, 204, product["name"], 32, C_TEXT, "700"),
        text(600, 250, yuan(v0["price_cents"]), 28, C_ACCENT, "700"),
        text(600, 296, "釉色", 14, C_MUTED),
    ]
    for i, v in enumerate((v0, v1)):
        x0 = 600 + i * 196
        out.append(
            f'<rect x="{x0}" y="310" width="184" height="56" rx="8" fill="{C_SURFACE}" '
            f'stroke="{C_PRIMARY}" stroke-width="{2 if i == 0 else 1}"/>'
        )
        out.append(f'<circle cx="{x0 + 26}" cy="338" r="10" fill="{GLAZES[v["glaze"]][0]}" stroke="{C_BORDER}"/>')
        out.append(text(x0 + 46, 334, v["glaze"], 16, C_TEXT, "700"))
        out.append(text(x0 + 46, 354, yuan(v["price_cents"]), 14, C_MUTED))
    out.append(f'<rect x="600" y="390" width="144" height="48" rx="8" fill="{C_SURFACE}" stroke="{C_BORDER}"/>')
    out.append(text(624, 421, "−", 18, C_TEXT, "400", "middle"))
    out.append(text(672, 421, "1", 16, C_TEXT, "400", "middle"))
    out.append(text(720, 421, "+", 18, C_TEXT, "400", "middle"))
    out.append(f'<rect x="760" y="390" width="220" height="48" rx="8" fill="{C_PRIMARY}"/>')
    out.append(text(870, 421, "加入购物车", 16, C_SURFACE, "400", "middle"))
    out.append(text(600, 510, "手工拉坯成型，小批量窑烧，釉色与器形略有差异。", 14, C_MUTED))
    out.append(text(600, 534, f"规格：{v0['glaze']} · {yuan(v0['price_cents'])}", 14, C_MUTED))
    out.append(text(600, 580, "← 返回商品列表", 16, C_PRIMARY))
    out.append(ref_footer(724))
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


def catalog_js(parsed, products) -> str:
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
            "body": body, "shade": shade, "light": light, "speckle": speckle,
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
        "  /* 用模板 + 釉色生成图片的 data URI（与 02-inputs/images/ 下的主图逐字节一致）。 */",
        "  function svgFor(product, glaze) {",
        '    var g = GLAZES[glaze] || { "body": "#999999", "shade": "#666666", "light": "#CCCCCC", "speckle": false };',
        '    var svg = product.image_tpl.split("%SPECKLE%").join(g.speckle ? product.speckle : "")',
        '      .split("%BODY%").join(g.body)',
        '      .split("%SHADE%").join(g.shade)',
        '      .split("%LIGHT%").join(g.light);',
        '    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);',
        "  }",
        "",
        "  global.CATALOG = {",
        f"    brand: {j(BRAND_NAME)},",
        f"    categories: {j(CATEGORIES)},",
        "    glazes: GLAZES,",
        "    products: PRODUCTS,",
        "    variants: VARIANTS,",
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
        p["image_tpl"] = product_template(p["product_id"], p["name"])
        out[f'02-inputs/images/{p["image"]}'] = render(p["image_tpl"], p["variants"][0]["glaze"])
    out["02-inputs/参考图-首页.svg"] = ref_home(products)
    out["02-inputs/参考图-商品详情.svg"] = ref_detail(products[0])
    out["03-reference/assets/catalog.js"] = catalog_js(parsed, products)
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
