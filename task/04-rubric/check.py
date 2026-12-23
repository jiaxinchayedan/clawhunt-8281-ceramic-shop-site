#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""04-rubric/check.py —— 逐条判定 rubric.md 的 11 条判据与 6 条交付完整性断言。

用法（在任意工作目录下）：
    python 04-rubric/check.py
    python task/04-rubric/check.py

依赖：Python 3 标准库 + Playwright（含 Chromium）：`pip install playwright` 后执行 `playwright install chromium`。
缺依赖时脚本以退出码 2 结束并打印安装命令（页面类判据不会在缺依赖时被跳过）。
输出：每行 PASS|FAIL  判据编号  判据名  实测值；全部通过时退出码 0，否则 1。
页面类判据分别用 file:// 与本地服务（127.0.0.1 的随机空闲端口）各跑一遍。
"""

from __future__ import annotations

import csv
import functools
import re
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
TASK = HERE.parent
REF = TASK / "03-reference"
BRIEF = TASK / "01-brief" / "需求原文.md"
RUBRIC = TASK / "04-rubric" / "rubric.md"
LICENSES = TASK / "05-licenses" / "来源与授权.md"
CATALOG_CSV = TASK / "02-inputs" / "catalog.csv"
IMAGES = TASK / "02-inputs" / "images"

VIEWPORT = {"width": 1280, "height": 800}
CSV_FIELDS = ["product_id", "name", "category", "glaze", "price_cents"]
PAGES = [("index.html", "首页"), ("product.html", "商品详情"), ("cart.html", "购物车"), ("checkout.html", "结算")]
PAGE_FILES = {file for file, _ in PAGES}

PAGE_CHECKS = [
    ("V1", "主色与按钮圆角取自品牌规范"),
    ("V2", "视口内没有横向滚动条"),
    ("V3", "关键元素同屏可见且互不重叠"),
    ("F1", "首页列出全部商品并按分类筛选"),
    ("F2", "详情页选釉色后加入购物车"),
    ("F3", "购物车数量增减与小计"),
    ("F4", "刷新页面后购物车数量与刷新前一致"),
    ("F5", "结算表单校验与订单确认"),
    ("Q1", "购物车小计等于各规格单价乘数量之和"),
    ("Q2", "页面读到的 48 个规格与 catalog.csv 逐行一致"),
    ("Q3", "两种启动方式都能打开四页且零外链"),
]

# V3：key 是首屏关键元素；items 是页面上的重复条目，全量两两比对
V3_CONFIG = {
    "index.html": {
        "key": [".brand", ".cart-link", ".hero-title", ".hero-figure", "main h1", "#category-filters"],
        "items": ".product-card",
    },
    "product.html": {
        "key": [".brand", ".cart-link", "#product-name", ".product-media", "#glaze-options", "#add-to-cart"],
        "items": ".glaze-option",
    },
    "cart.html": {"key": [".brand", ".cart-link", "main h1", "#cart-summary"], "items": ".cart-row"},
    "checkout.html": {
        "key": [
            ".brand", ".cart-link", "main h1", "#field-name", "#field-phone", "#field-address",
            "#submit-order", "#order-summary",
        ],
        "items": "#summary-items li",
    },
}

LICENSE_NAME = "本单样本许可"
LICENSE_STATEMENT = (
    "上述自拟、自绘、自写的素材与代码按「本单样本许可」授权：授权委托方用于 AI 模型训练与评测，"
    "允许改写加工；样本仅供委托方评测与训练，不转售，不向第三方再分发。"
)
# 授权文档里不应出现的许可名；否定短语末尾的三个字只允许出现在否定短语里。用拼接写法，源码里不留字面量。
FORBIDDEN_LICENSE = "CC BY" + " 4.0"
REDISTRIBUTE = "再" + "分发"
NO_REDISTRIBUTE = "不向第三方" + REDISTRIBUTE

REQUIRED_FILES = [
    "01-brief/需求原文.md", "02-inputs/catalog.csv", "02-inputs/参考图-首页.svg",
    "02-inputs/参考图-商品详情.svg", "03-reference/index.html", "03-reference/product.html",
    "03-reference/cart.html", "03-reference/checkout.html", "03-reference/assets/site.css",
    "03-reference/assets/catalog.js", "03-reference/assets/cart.js", "03-reference/README.md",
    "04-rubric/rubric.md", "04-rubric/check.py", "05-licenses/来源与授权.md", "tools/gen_assets.py",
]


# --------------------------------------------------------------------------
# 通用工具
# --------------------------------------------------------------------------

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_csv() -> list[dict]:
    with open(CATALOG_CSV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


ROWS = load_csv()


def variants_of(product_id: str) -> list[dict]:
    return [row for row in ROWS if row["product_id"] == product_id]


def product_ids() -> list:
    ids = []
    for row in ROWS:
        if row["product_id"] not in ids:
            ids.append(row["product_id"])
    return ids


def price_of(product_id: str, glaze: str) -> int:
    for row in ROWS:
        if row["product_id"] == product_id and row["glaze"] == glaze:
            return int(row["price_cents"])
    raise KeyError((product_id, glaze))


def yuan(cents: int) -> str:
    return "¥%d.%02d" % (cents // 100, cents % 100)


def expected_price_label(product_id: str) -> str:
    """首页卡片的价格文字：最低在售规格价；在售规格不同价时加「起」。"""
    prices = [int(row["price_cents"]) for row in variants_of(product_id) if int(row["price_cents"]) > 0]
    if not prices:
        return "已售罄"
    return yuan(min(prices)) + (" 起" if max(prices) > min(prices) else "")


def expected_glazes(product_id: str) -> list:
    return [
        row["glaze"] + ("售罄" if int(row["price_cents"]) == 0 else "")
        for row in variants_of(product_id)
    ]


def hex_to_rgb(value: str) -> str:
    value = value.strip().lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgb({r}, {g}, {b})"


def md_tables(text: str) -> dict:
    """收集 Markdown 里两列表格的「键 -> 值」。"""
    rows = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 2 or not cells[0] or set(cells[0]) <= set("-: "):
            continue
        rows[cells[0]] = cells[1]
    return rows


def md_sections(text: str) -> list[tuple[str, str]]:
    """按二级标题切分，返回 [(标题, 正文)]。"""
    parts = re.split(r"^##\s+(.+?)\s*$", text, flags=re.M)
    return list(zip(parts[1::2], parts[2::2]))


def parse_brief() -> dict:
    text = read_text(BRIEF)
    tables = md_tables(text)

    def value(key: str) -> str:
        # 表格里写成「墨色（标题、正文）」时，按「墨色」取
        if key in tables:
            return tables[key]
        for k, v in tables.items():
            if k.startswith(key + "（"):
                return v
        return ""

    brief = {key: value(key) for key in (
        "场景", "题型", "难度", "页面标题", "主色", "主色（悬停）", "禁用底色", "墨色", "淡墨",
        "按钮圆角", "正文字号", "店名字号", "详情价格字号", "购物车合计字号", "主视觉标题字号", "主视觉副标题颜色",
    )}
    requirements = set()
    for title, body in md_sections(text):
        if title == "需求条目":
            requirements = {"R" + n for n in re.findall(r"\*\*R(\d+)\s", body)}
    brief["requirements"] = requirements
    return brief


GROUP_RE = re.compile(r"^(视觉|功能|定量)（(\d+) 条）$")


def parse_rubric() -> tuple[list[dict], dict]:
    items = []
    groups = {}
    for title, body in md_sections(read_text(RUBRIC)):
        m = GROUP_RE.match(title)
        if not m:
            continue
        groups[m.group(1)] = int(m.group(2))
        for cid, name, content in re.findall(r"^### ([A-Z]\d+) (.+?)\n(.*?)(?=^### |\Z)", body, flags=re.M | re.S):
            fields = dict(re.findall(r"^- (对应需求|判定方法|达标条件|对应断言)：(.*)$", content, flags=re.M))
            items.append({
                "id": cid,
                "name": name.strip(),
                "group": m.group(1),
                "requirements": sorted(set(re.findall(r"R\d+", fields.get("对应需求", ""))), key=lambda s: int(s[1:])),
                "method": fields.get("判定方法", "").strip(),
                "criterion": fields.get("达标条件", "").strip(),
                "assertions": re.findall(r"`([A-Z]\d+)`", fields.get("对应断言", "")),
            })
    return items, groups


def req_sort(values) -> list:
    return sorted(values, key=lambda s: int(s[1:]))


class Result:
    def __init__(self, cid: str, name: str):
        self.id = cid
        self.name = name
        self.parts = []
        self.ok = True

    def check(self, label: str, ok: bool, measured) -> bool:
        self.parts.append(f"{label}={measured}")
        if not ok:
            self.ok = False
        return ok

    def fail(self, message: str) -> None:
        self.parts.append(f"异常={message}")
        self.ok = False

    def line(self, tag: str = "") -> str:
        status = "PASS" if self.ok else "FAIL"
        return f"{status}  {self.id}  {self.name}  {tag}{'；'.join(self.parts)}"


# --------------------------------------------------------------------------
# 交付完整性断言 S1–S6
# --------------------------------------------------------------------------

def check_s1() -> Result:
    r = Result("S1", "目录与约定文件齐全")
    required_dirs = ["01-brief", "02-inputs", "03-reference", "04-rubric"]
    required_files = REQUIRED_FILES
    missing = [d for d in required_dirs if not (TASK / d).is_dir()]
    missing += [f for f in required_files if not (TASK / f).is_file()]
    r.check("缺失", not missing, "、".join(missing) or "无")
    images = sorted(p.name for p in IMAGES.glob("*.svg")) if IMAGES.is_dir() else []
    r.check("主图数", len(images) == 24, len(images))
    ids = {row["product_id"] for row in ROWS}
    fields_ok = bool(ROWS) and list(ROWS[0].keys()) == CSV_FIELDS
    r.check(
        "catalog.csv",
        fields_ok and len(ROWS) == 48 and len(ids) == 24,
        f"{len(ids)} 个商品 / {len(ROWS)} 个规格行 / 字段 {'、'.join(CSV_FIELDS)}",
    )
    return r


def check_s2() -> Result:
    r = Result("S2", "R1–R8 与判据双向覆盖")
    brief = parse_brief()
    items, _ = parse_rubric()
    expected = {f"R{i}" for i in range(1, 9)}
    defined = brief["requirements"]
    r.check("需求原文定义", defined == expected, "、".join(req_sort(defined)) or "无")
    unknown = req_sort({req for it in items for req in it["requirements"]} - defined)
    r.check("判据引用了不存在的 R", not unknown, "、".join(unknown) or "无")
    no_req = [it["id"] for it in items if not it["requirements"]]
    r.check("未对应需求的判据", not no_req, "、".join(no_req) or "无")
    covered = {req for it in items if it["group"] in ("功能", "定量") for req in it["requirements"]}
    missing = req_sort(expected - covered)
    r.check("功能/定量判据未覆盖的 R", not missing, "、".join(missing) or "无")
    known = {cid for cid, _ in PAGE_CHECKS}
    bad = [
        f'{it["id"]}→{"、".join(it["assertions"]) or "无"}'
        for it in items if it["assertions"] != [it["id"]] or it["id"] not in known
    ]
    r.check("声明的断言编号", not bad, "、".join(bad) or f"{len(items)} 条判据都对应 check.py 的同名断言")
    return r


def check_s3() -> Result:
    r = Result("S3", "判据分组与字段")
    items, groups = parse_rubric()
    counts = {g: sum(1 for it in items if it["group"] == g) for g in ("视觉", "功能", "定量")}
    want = {"视觉": 3, "功能": 5, "定量": 3}
    r.check("分组条数", groups == want and counts == want, f"视觉 {counts['视觉']} / 功能 {counts['功能']} / 定量 {counts['定量']}")
    incomplete = [it["id"] for it in items if not (it["method"] and it["criterion"] and it["assertions"])]
    r.check("缺字段的判据", not incomplete, "、".join(incomplete) or "无")
    not_yes_no = [it["id"] for it in items if "（是/否）" not in it["criterion"]]
    r.check("达标条件未写成是/否", not not_yes_no, "、".join(not_yes_no) or "无")
    names = {it["id"]: it["name"] for it in items}
    mismatch = [cid for cid, name in PAGE_CHECKS if names.get(cid) != name]
    r.check("判据名与断言名不一致", not mismatch, "、".join(mismatch) or "无")
    return r


def check_s4() -> Result:
    r = Result("S4", "来源与授权条目覆盖")
    text = read_text(LICENSES)
    lines = text.splitlines()
    # 只核对交付清单里 02-inputs/ 与 03-reference/ 下的文件（含 24 张主图）；委托方另存的文件不需要授权条目。
    expected = [TASK / f for f in REQUIRED_FILES if f.startswith(("02-inputs/", "03-reference/"))]
    expected += sorted(IMAGES.glob("*.svg")) if IMAGES.is_dir() else []
    files = sorted(p for p in expected if p.is_file())
    rels = [p.relative_to(TASK).as_posix() for p in files]

    def entries(rel: str) -> list:
        return [line for line in lines if f"`{rel}`" in line]

    missing = [rel for rel in rels if not entries(rel)]
    unlicensed = [rel for rel in rels if entries(rel) and not all(LICENSE_NAME in line for line in entries(rel))]
    r.check("无条目的文件", not missing, "、".join(missing) or "无")
    r.check(f"许可列不是{LICENSE_NAME}的文件", not unlicensed, "、".join(unlicensed) or f"{len(rels)} 个文件的条目都标注{LICENSE_NAME}")
    lack = [word for word in ("训练", "评测", "改写加工", "不转售") if word not in text]
    ok = (
        not lack
        and LICENSE_STATEMENT in text
        and FORBIDDEN_LICENSE not in text
        and text.count(REDISTRIBUTE) == text.count(NO_REDISTRIBUTE)
    )
    r.check(
        "授权声明", ok,
        "声明与约定写法一致，覆盖训练、评测、改写加工、不转售、不向第三方再分发，全文无 " + FORBIDDEN_LICENSE
        if ok else f"缺：{'、'.join(lack) or '声明原文'}；{FORBIDDEN_LICENSE} 出现={FORBIDDEN_LICENSE in text}",
    )
    return r


def check_s5() -> Result:
    r = Result("S5", "选题段与四页标题一致")
    brief = parse_brief()
    scene, kind, level = brief["场景"], brief["题型"], brief["难度"]
    left_rule = brief["页面标题"].split("｜")[0]
    brand = left_rule.split("·")[1].strip() if "·" in left_rule else ""
    r.check("选题段", bool(scene and kind and level and brand), f"场景={scene}；题型={kind}；难度={level}；店名={brand}")
    problems = []
    for file, page in PAGES:
        html = read_text(REF / file)
        m = re.search(r"<title>(.*?)</title>", html, flags=re.S)
        title = m.group(1).strip() if m else ""
        left, sep, right = title.partition("｜")
        parts = [p.strip() for p in right.split("·")] if sep else []
        header = re.search(r'<span class="brand-name">([^<]*)</span>', html)
        if not (sep and parts == [scene, kind, level] and left == f"{page} · {brand}" and header and header.group(1) == brand):
            problems.append(f"{file}「{title}」")
    r.check("四页标题与页头店名", not problems, "、".join(problems) or f"四页标题都是「页面名 · {brand}｜{scene} · {kind} · {level}」，页头店名一致")
    return r


def check_s6() -> Result:
    r = Result("S6", "素材与 catalog.js 可复现")
    sys.path.insert(0, str(TASK / "tools"))
    import gen_assets  # noqa: E402  （sys.dont_write_bytecode 已置位，不写缓存）

    expected = gen_assets.render_all()
    diff = []
    for rel, text in expected.items():
        path = TASK / rel
        if not path.is_file():
            diff.append(rel + "（缺失）")
        elif path.read_bytes().replace(b"\r\n", b"\n") != text.encode("utf-8"):  # 容忍 Git 的 CRLF 转换
            diff.append(rel)
    r.check("不一致的生成物", not diff, "、".join(diff) or f"{len(expected)} 个文件逐字节一致")
    return r


STATIC_CHECKS = [
    ("S1", "目录与约定文件齐全", check_s1),
    ("S2", "R1–R8 与判据双向覆盖", check_s2),
    ("S3", "判据分组与字段", check_s3),
    ("S4", "来源与授权条目覆盖", check_s4),
    ("S5", "选题段与四页标题一致", check_s5),
    ("S6", "素材与 catalog.js 可复现", check_s6),
]


# --------------------------------------------------------------------------
# 页面类判据 V1–Q3（file:// 与 http:// 各跑一遍）
# --------------------------------------------------------------------------

class Mode:
    def __init__(self, browser, base: str, tag: str, brief: dict):
        self.base = base
        self.tag = tag
        self.brief = brief
        self.context = browser.new_context(viewport=VIEWPORT, locale="zh-CN")
        self.page = self.context.new_page()
        self.console_errors: list[str] = []
        self.requests: list[str] = []
        self.opened: set[str] = set()
        self.page_variants: dict = {}
        self.page_links: dict = {}
        self.results = {cid: Result(cid, name) for cid, name in PAGE_CHECKS}
        self.page.on("console", self._on_console)
        self.page.on("pageerror", self._on_pageerror)
        self.page.on("request", self._on_request)

    def _on_console(self, message) -> None:
        if message.type == "error":
            self.console_errors.append(message.text)

    def _on_pageerror(self, error) -> None:
        self.console_errors.append("pageerror: " + str(error))

    def _on_request(self, request) -> None:
        self.requests.append(request.url)

    def external_requests(self) -> list[str]:
        return [
            url for url in self.requests
            if not (url.startswith(self.base) or url.startswith("data:") or url.startswith("about:"))
        ]

    def goto(self, name: str, query: str = "") -> None:
        self.page.goto(self.base + name + query, wait_until="load")
        self.opened.add(name)
        self.page_variants[name] = self.page.evaluate("() => window.CATALOG ? window.CATALOG.variants : null")
        self.page_links[name] = self.page.evaluate(
            "() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))")
        self.page.mouse.move(1, 1)

    def badge(self) -> int:
        return int(self.page.get_attribute("#cart-count", "data-count"))

    # ---- 视觉 ----

    def check_v1(self, name: str) -> None:
        r = self.results["V1"]
        spec = self.brief
        need = (
            "主色", "主色（悬停）", "禁用底色", "墨色", "淡墨", "按钮圆角", "正文字号",
            "店名字号", "详情价格字号", "购物车合计字号", "主视觉标题字号", "主视觉副标题颜色",
        )
        lack = [key for key in need if not spec.get(key)]
        if lack:
            r.check(name, False, "需求原文的品牌规范表缺少：" + "、".join(lack))
            return
        css = read_text(REF / "assets/site.css")
        css_ok = all(
            token in css
            for token in (
                f"--accent: {spec['主色']}",
                f"--accent-deep: {spec['主色（悬停）']}",
                f"--disabled: {spec['禁用底色']}",
                f"--radius-btn: {spec['按钮圆角']}",
                f"--font-body: {spec['正文字号']}",
            )
        )
        data = self.page.evaluate("""() => {
            const shown = el => el.getClientRects().length > 0;
            const primary = [...document.querySelectorAll('.btn-primary')].filter(el => shown(el) && !el.disabled);
            const buttons = [...document.querySelectorAll('.btn')].filter(shown);
            const prices = [...document.querySelectorAll('.card-price, #product-price, .glaze-price, .cart-unit, .cart-subtotal, #summary-total, .summary-items .item-price, #checkout-total, .order-items .item-price, #order-total')].filter(shown);
            const fontOf = sel => { const el = document.querySelector(sel); return el && shown(el) ? getComputedStyle(el).fontSize : null; };
            const colorOf = sel => { const el = document.querySelector(sel); return el && shown(el) ? getComputedStyle(el).color : null; };
            return {
                primaryBg: primary.map(el => getComputedStyle(el).backgroundColor),
                radius: buttons.map(el => getComputedStyle(el).borderTopLeftRadius),
                bodyFont: getComputedStyle(document.body).fontSize,
                priceColors: prices.map(el => getComputedStyle(el).color),
                brandFont: fontOf('.brand'),
                heroFont: fontOf('.hero-title'),
                heroSubColor: colorOf('.hero-sub'),
                detailPriceFont: fontOf('#product-price'),
                cartTotalFont: fontOf('#summary-total')
            };
        }""")
        want_bg = hex_to_rgb(spec["主色"])
        bg_ok = sum(1 for c in data["primaryBg"] if c == want_bg)
        radius_ok = sum(1 for x in data["radius"] if x == spec["按钮圆角"])
        font_ok = data["bodyFont"] == spec["正文字号"]
        ink, soft = hex_to_rgb(spec["墨色"]), hex_to_rgb(spec["淡墨"])
        n_ink = sum(1 for c in data["priceColors"] if c == ink)
        n_soft = sum(1 for c in data["priceColors"] if c == soft)
        n_accent = sum(1 for c in data["priceColors"] if c == want_bg)
        price_ok = n_accent == 0 and n_ink + n_soft == len(data["priceColors"])
        sizes = [
            (data["brandFont"], spec["店名字号"]),
            (data["heroFont"], spec["主视觉标题字号"]),
            (data["detailPriceFont"], spec["详情价格字号"]),
            (data["cartTotalFont"], spec["购物车合计字号"]),
        ]
        present = [(got, want) for got, want in sizes if got is not None]
        size_ok = all(got == want for got, want in present)
        sub_ok = data["heroSubColor"] is None or data["heroSubColor"] == hex_to_rgb(spec["主视觉副标题颜色"])
        ok = css_ok and bool(data["primaryBg"]) and bg_ok == len(data["primaryBg"]) \
            and bool(data["radius"]) and radius_ok == len(data["radius"]) and font_ok \
            and price_ok and size_ok and sub_ok
        r.check(
            name, ok,
            f"site.css 变量一致={css_ok}，可点主按钮 {bg_ok}/{len(data['primaryBg'])} 个背景 {want_bg}，"
            f"按钮 {radius_ok}/{len(data['radius'])} 个圆角 {spec['按钮圆角']}，正文 {data['bodyFont']}，"
            f"价格 {len(data['priceColors'])} 处（墨色 {n_ink}、淡墨 {n_soft}、强调色 {n_accent}），"
            f"字号族 {len(present)} 项一致={size_ok}，主视觉副标题颜色一致={sub_ok}",
        )

    def check_v2(self, name: str) -> None:
        r = self.results["V2"]
        m = self.page.evaluate("""() => {
            const main = document.querySelector('main');
            return {
                scrollWidth: document.documentElement.scrollWidth,
                innerWidth: window.innerWidth,
                mainHeight: Math.round(main.getBoundingClientRect().height),
                textLength: main.innerText.trim().length
            };
        }""")
        ok = m["scrollWidth"] <= m["innerWidth"] and m["mainHeight"] > 200 and m["textLength"] > 20
        r.check(name, ok, f"滚动宽 {m['scrollWidth']} / 视口宽 {m['innerWidth']}，主体高 {m['mainHeight']}")

    def check_v3(self, name: str, label: str = "") -> None:
        """关键元素同屏；重复条目全量两两比对并逐个滚入视口；每张图片加载完成且有渲染尺寸。"""
        r = self.results["V3"]
        cfg = V3_CONFIG[name]
        self.page.wait_for_function("() => [...document.images].every(img => img.complete)", timeout=5000)
        data = self.page.evaluate("""(cfg) => {
            const vw = window.innerWidth, vh = window.innerHeight;
            const doc = (el) => {
                const b = el.getBoundingClientRect();
                return { left: b.left + window.scrollX, top: b.top + window.scrollY, right: b.right + window.scrollX, bottom: b.bottom + window.scrollY };
            };
            const keyEls = cfg.key.map(sel => document.querySelector(sel));
            const itemEls = [...document.querySelectorAll(cfg.items)];
            const all = keyEls.map((el, i) => ({ el, label: cfg.key[i] }))
                .concat(itemEls.map((el, i) => ({ el, label: cfg.items + '[' + (i + 1) + ']' })));
            const boxes = all.map(({ el }) => el ? doc(el) : null);
            const key = all.slice(0, keyEls.length).map(({ el, label }) => {
                if (!el) return { label, missing: true };
                const b = el.getBoundingClientRect();
                return { label, inView: b.width > 0 && b.height > 0 && b.left >= 0 && b.top >= 0 && b.right <= vw && b.bottom <= vh };
            });
            const items = all.slice(keyEls.length).map(({ el, label }, i) => {
                if (!el) return { label, missing: true };
                const d = boxes[keyEls.length + i];
                const visible = d.right > d.left && d.bottom > d.top;
                el.scrollIntoView({ block: 'center' });
                const b = el.getBoundingClientRect();
                return { label, visible, inView: visible && b.left >= 0 && b.right <= vw && b.top >= 0 && b.bottom <= vh };
            });
            window.scrollTo(0, 0);
            let pairs = 0;
            const overlaps = [];
            for (let i = 0; i < all.length; i++) {
                for (let j = i + 1; j < all.length; j++) {
                    const a = all[i].el, b = all[j].el;
                    if (!a || !b || a.contains(b) || b.contains(a)) continue;
                    pairs++;
                    const p = boxes[i], q = boxes[j];
                    if (p.left < q.right && q.left < p.right && p.top < q.bottom && q.top < p.bottom) {
                        overlaps.push(all[i].label + '×' + all[j].label);
                    }
                }
            }
            // 还没显示出来的界面（带 hidden 属性）里的图片不算
            const imgs = [...document.images].filter(img => !img.closest('[hidden]')).map(img => {
                const b = img.getBoundingClientRect();
                return { complete: img.complete, naturalWidth: img.naturalWidth, w: b.width, h: b.height };
            });
            return { key, items, pairs, overlaps, imgs };
        }""", cfg)
        missing = [k["label"] for k in data["key"] if k.get("missing")] + [i["label"] for i in data["items"] if i.get("missing")]
        key_out = [k["label"] for k in data["key"] if not k.get("missing") and not k["inView"]]
        item_hidden = [i["label"] for i in data["items"] if not i.get("missing") and not i["visible"]]
        item_out = [i["label"] for i in data["items"] if not i.get("missing") and i["visible"] and not i["inView"]]
        overlaps = data["overlaps"]
        imgs = data["imgs"]
        img_ok = sum(1 for i in imgs if i["complete"] and i["naturalWidth"] > 0 and i["w"] > 0 and i["h"] > 0)
        ok = not missing and not key_out and not item_hidden and not item_out and not overlaps and img_ok == len(imgs)
        detail = (
            f"关键元素 {len(data['key'])} 个同屏；条目 {len(data['items'])} 个逐个滚入视口，"
            f"{data['pairs'] - len(overlaps)}/{data['pairs']} 对不相交；图片 {img_ok}/{len(imgs)} 张加载且可见"
        )
        if missing:
            detail += "，缺失 " + "、".join(missing)
        if key_out:
            detail += "，关键元素不在视口内 " + "、".join(key_out)
        if item_hidden:
            detail += "，条目无尺寸 " + "、".join(item_hidden)
        if item_out:
            detail += "，条目滚入视口后越界 " + "、".join(item_out)
        if overlaps:
            detail += "，重叠 " + "、".join(overlaps[:5]) + (" 等" if len(overlaps) > 5 else "")
        if img_ok != len(imgs):
            detail += f"，图片未加载或不可见 {len(imgs) - img_ok} 张"
        r.check(label or name, ok, detail)

    # ---- 功能 ----

    def check_f1(self) -> None:
        r = self.results["F1"]
        page = self.page

        def cards():
            return page.evaluate("""() => [...document.querySelectorAll('.product-card')]
                .filter(el => el.getClientRects().length > 0)
                .map(el => ({
                    id: el.dataset.productId,
                    category: el.dataset.category,
                    name: el.querySelector('.card-name').textContent.trim(),
                    price: el.querySelector('.card-price').textContent.trim(),
                    href: el.querySelector('.card-link').getAttribute('href'),
                    glazes: [...el.querySelectorAll('.card-glazes .chip')].map(chip => chip.textContent.trim())
                }))""")

        def expected_ids(cat: str) -> list:
            ids = []
            for row in ROWS:
                if (cat == "全部" or row["category"] == cat) and row["product_id"] not in ids:
                    ids.append(row["product_id"])
            return ids

        def card_ok(c: dict) -> bool:
            rows = variants_of(c["id"])
            return (
                c["name"] == rows[0]["name"]
                and c["category"] == rows[0]["category"]
                and c["price"] == expected_price_label(c["id"])
                and c["href"] == "product.html?id=" + c["id"]
                and c["glazes"] == expected_glazes(c["id"])
            )

        def shown_ok(got: list, cat: str) -> bool:
            return (
                [c["id"] for c in got] == expected_ids(cat)
                and all(card_ok(c) for c in got)
                and (cat == "全部" or all(c["category"] == cat for c in got))
            )

        cats = ["全部"]
        for row in ROWS:
            if row["category"] not in cats:
                cats.append(row["category"])

        hero = page.evaluate("""() => ({
            title: document.getElementById('hero-title').textContent.trim(),
            controls: document.querySelectorAll('.hero a, .hero button, .hero input').length,
            imageWidth: document.getElementById('hero-image').naturalWidth
        })""")
        hero_ok = hero["title"] == "泥火成器" and hero["controls"] == 0 and hero["imageWidth"] > 0
        r.check("主视觉带", hero_ok, f'品牌语「{hero["title"]}」，可操作元素 {hero["controls"]} 个，主视觉图原始宽度 {hero["imageWidth"]}')

        first = cards()
        r.check("初始列表", shown_ok(first, "全部"), f"{len(first)} 件，名称/分类/釉色/价格/链接与 catalog.csv 一致={all(card_ok(c) for c in first)}")
        buttons = page.evaluate("""() => [...document.querySelectorAll('.filter-btn')]
            .map(b => ({ cat: b.dataset.category, text: b.textContent.trim() }))""")
        btn_ok = [b["cat"] for b in buttons] == cats and all(
            b["text"].startswith(b["cat"]) and str(len(expected_ids(b["cat"]))) in b["text"] for b in buttons
        )
        r.check("分类按钮", btn_ok, f"{len(buttons)} 个：" + "、".join(b["text"] for b in buttons))
        for cat in cats[1:]:
            page.click(f'.filter-btn[data-category="{cat}"]')
            got = cards()
            pressed = page.get_attribute(f'.filter-btn[data-category="{cat}"]', "aria-pressed")
            summary = page.inner_text("#result-summary")
            ok = shown_ok(got, cat) and pressed == "true" and f"{len(got)} 件" in summary
            r.check(cat, ok, f"{len(got)} 件")
        page.click('.filter-btn[data-category="全部"]')
        got = cards()
        r.check("全部", shown_ok(got, "全部"), f"{len(got)} 件")

    def product_state(self) -> dict:
        return self.page.evaluate("""() => {
            const checked = document.querySelector('input[name="glaze"]:checked');
            const btn = document.getElementById('add-to-cart');
            return {
                selected: checked ? checked.value : null,
                price: document.getElementById('product-price').textContent.trim(),
                name: document.getElementById('product-name').textContent.trim(),
                image: document.getElementById('product-image').getAttribute('src'),
                disabled: btn.disabled,
                buttonText: btn.textContent.trim()
            };
        }""")

    def check_f2_catalog(self) -> None:
        """逐个打开 24 件商品的详情页，比对釉色选项、默认选中、价格与图片。"""
        r = self.results["F2"]
        page = self.page
        bad = []
        for pid in product_ids():
            self.goto("product.html", "?id=" + pid)
            data = page.evaluate("""() => {
                const img = document.getElementById('product-image');
                const box = img.getBoundingClientRect();
                const checked = document.querySelector('input[name="glaze"]:checked');
                return {
                    name: document.getElementById('product-name').textContent.trim(),
                    options: [...document.querySelectorAll('.glaze-option')].map(el => ({
                        glaze: el.querySelector('.glaze-name').textContent.trim(),
                        price: el.querySelector('.glaze-price').textContent.trim(),
                        soldOut: el.dataset.soldOut === 'true'
                    })),
                    selected: checked ? checked.value : null,
                    price: document.getElementById('product-price').textContent.trim(),
                    disabled: document.getElementById('add-to-cart').disabled,
                    imageOk: img.complete && img.naturalWidth > 0 && box.width > 0 && box.height > 0
                };
            }""")
            rows = variants_of(pid)
            want_options = [
                {
                    "glaze": row["glaze"],
                    "price": "已售罄" if int(row["price_cents"]) == 0 else yuan(int(row["price_cents"])),
                    "soldOut": int(row["price_cents"]) == 0,
                }
                for row in rows
            ]
            first_avail = [row for row in rows if int(row["price_cents"]) > 0][0]
            ok = (
                data["name"] == rows[0]["name"]
                and data["options"] == want_options
                and data["selected"] == first_avail["glaze"]
                and data["price"] == yuan(int(first_avail["price_cents"]))
                and data["disabled"] is False
                and data["imageOk"] is True
            )
            if not ok:
                bad.append(pid)
        r.check(
            "全部商品详情", not bad,
            f"{len(product_ids()) - len(bad)}/{len(product_ids())} 件的釉色选项、默认选中、价格与主图同 catalog.csv 一致"
            + (f"，不一致：{'、'.join(bad)}" if bad else ""),
        )

    def check_f2_p01(self) -> None:
        r = self.results["F2"]
        page = self.page
        v1, v2 = variants_of("P01")
        state = self.product_state()
        ok = state["selected"] == v1["glaze"] and state["price"] == yuan(int(v1["price_cents"])) \
            and state["name"] == v1["name"] and not state["disabled"]
        r.check("默认釉色", ok, f'{state["selected"]} {state["price"]}')
        before = state["image"]
        page.click(f'.glaze-option[data-glaze="{v2["glaze"]}"]')
        state = self.product_state()
        ok = state["selected"] == v2["glaze"] and state["price"] == yuan(int(v2["price_cents"])) \
            and state["image"] != before and not state["disabled"]
        r.check("切换釉色", ok, f'{state["selected"]} {state["price"]}，主图已换={state["image"] != before}')
        before_badge = self.badge()
        page.click("#add-to-cart")
        after_badge = self.badge()
        feedback = page.inner_text("#cart-feedback")
        ok = after_badge == before_badge + 1 and "已加入购物车" in feedback
        r.check("加入购物车", ok, f"角标 {before_badge}→{after_badge}，提示「{feedback}」")
        page.fill("#qty-input", "150")
        page.dispatch_event("#qty-input", "change")
        clamped = page.input_value("#qty-input")
        page.click("#qty-inc")
        after_inc = page.input_value("#qty-input")
        r.check("数量上限", clamped == "99" and after_inc == "99", f"填 150 触发 change → {clamped}，再点 + → {after_inc}")
        page.fill("#qty-input", "1")
        page.dispatch_event("#qty-input", "change")

    def check_f2_sold_out(self) -> None:
        r = self.results["F2"]
        page = self.page
        sold = [row for row in variants_of("P04") if int(row["price_cents"]) == 0][0]
        avail = [row for row in variants_of("P04") if int(row["price_cents"]) > 0][0]
        page.click(f'.glaze-option[data-glaze="{sold["glaze"]}"]')
        state = self.product_state()
        before_badge = self.badge()
        page.evaluate("() => document.getElementById('add-to-cart').click()")
        after_badge = self.badge()
        ok = state["selected"] == sold["glaze"] and state["disabled"] is True \
            and state["buttonText"] == "已售罄" and state["price"] == "已售罄" and after_badge == before_badge
        r.check(
            "售罄规格", ok,
            f'{sold["glaze"]}：disabled={state["disabled"]}，按钮「{state["buttonText"]}」，'
            f"脚本点击后角标 {before_badge}→{after_badge}",
        )
        page.click(f'.glaze-option[data-glaze="{avail["glaze"]}"]')
        state = self.product_state()
        ok = state["disabled"] is False and state["buttonText"] == "加入购物车"
        r.check("在售规格", ok, f'{avail["glaze"]}：disabled={state["disabled"]}，按钮「{state["buttonText"]}」')

    def add_to_cart(self, product_id: str, variant_index: int, qty: int) -> tuple:
        glaze = variants_of(product_id)[variant_index]["glaze"]
        self.goto("product.html", "?id=" + product_id)
        self.page.click(f'.glaze-option[data-glaze="{glaze}"]')
        self.page.fill("#qty-input", str(qty))
        self.page.dispatch_event("#qty-input", "change")
        self.page.click("#add-to-cart")
        return (product_id, glaze, qty)

    def cart_rows(self, page=None) -> list:
        return (page or self.page).evaluate("""() => [...document.querySelectorAll('.cart-row')].map(el => ({
            id: el.dataset.productId,
            glaze: el.dataset.glaze,
            price: Number(el.dataset.priceCents),
            qty: Number(el.dataset.qty),
            line: Number(el.dataset.lineCents),
            qtyText: el.querySelector('.qty-value').textContent.trim(),
            lineText: el.querySelector('.cart-subtotal').textContent.trim(),
            unitText: el.querySelector('.cart-unit').textContent.trim()
        }))""")

    def cart_summary(self, page=None) -> dict:
        return (page or self.page).evaluate("""() => {
            const total = document.getElementById('summary-total');
            return {
                cents: Number(total.dataset.cents),
                text: total.textContent.trim(),
                count: document.getElementById('summary-count').textContent.trim()
            };
        }""")

    @staticmethod
    def cart_consistent(rows: list, summary: dict) -> bool:
        total = 0
        count = 0
        for x in rows:
            if x["line"] != x["price"] * x["qty"] or x["lineText"] != yuan(x["line"]) \
                    or x["unitText"] != "单价 " + yuan(x["price"]) or x["qtyText"] != str(x["qty"]):
                return False
            total += x["line"]
            count += x["qty"]
        return summary["cents"] == total and summary["text"] == yuan(total) and summary["count"] == f"共 {count} 件"

    def check_f3_empty(self) -> None:
        r = self.results["F3"]
        data = self.page.evaluate("""() => ({
            rows: document.querySelectorAll('.cart-row').length,
            emptyVisible: document.getElementById('cart-empty').getClientRects().length > 0,
            layoutVisible: document.getElementById('cart-layout').getClientRects().length > 0,
            emptyText: document.getElementById('cart-empty').innerText
        })""")
        ok = data["rows"] == 0 and data["emptyVisible"] and not data["layoutVisible"] \
            and "购物车是空的" in data["emptyText"]
        r.check("空购物车", ok, f'商品行 {data["rows"]}，空状态可见={data["emptyVisible"]}，文案「{data["emptyText"].splitlines()[0]}」')

    def check_f3_filled(self, items: list) -> list:
        r = self.results["F3"]
        page = self.page
        a, b, c, d = items  # 依次为：数量 1、3、1、99 的四行

        def row_sel(item):
            return f'.cart-row[data-product-id="{item[0]}"][data-glaze="{item[1]}"]'

        def qty_of(rows_now, item):
            return [x["qty"] for x in rows_now if (x["id"], x["glaze"]) == (item[0], item[1])][0]

        def has(rows_now, item):
            return (item[0], item[1]) in [(x["id"], x["glaze"]) for x in rows_now]

        rows = self.cart_rows()
        summary = self.cart_summary()
        consistent = self.cart_consistent(rows, summary)
        ok = [(x["id"], x["glaze"], x["qty"]) for x in rows] == [tuple(i) for i in items] and consistent
        r.check("加入后", ok, f"{len(rows)} 行，显示数量、小计与合计自洽={consistent}，合计 {summary['text']}")

        page.click(row_sel(d) + ' [data-action="inc"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        qty = qty_of(rows, d)
        r.check("上限 99", qty == 99 and self.cart_consistent(rows, summary), f"{d[0]} 数量 {qty}，合计 {summary['text']}")

        page.click(row_sel(a) + ' [data-action="inc"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        qty = qty_of(rows, a)
        r.check("加一", qty == a[2] + 1 and self.cart_consistent(rows, summary), f"{a[0]} {a[1]} {a[2]}→{qty}，合计 {summary['text']}")

        page.click(row_sel(a) + ' [data-action="dec"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        qty = qty_of(rows, a)
        r.check("减一", qty == a[2] and self.cart_consistent(rows, summary), f"{a[0]} {a[1]} {a[2] + 1}→{qty}，合计 {summary['text']}")

        page.click(row_sel(c) + ' [data-action="dec"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        ok = not has(rows, c) and len(rows) == 3 and self.cart_consistent(rows, summary)
        r.check("减到 0", ok, f"{c[0]} {c[1]} 1→0 后该行消失={not has(rows, c)}，剩 {len(rows)} 行，合计 {summary['text']}")

        page.click(row_sel(b) + ' [data-action="dec"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        qty = qty_of(rows, b)
        r.check("再减一", qty == b[2] - 1 and self.cart_consistent(rows, summary), f"{b[0]} {b[1]} {b[2]}→{qty}，合计 {summary['text']}")

        page.click(row_sel(d) + ' [data-action="remove"]')
        rows, summary = self.cart_rows(), self.cart_summary()
        ok = not has(rows, d) and len(rows) == 2 and self.cart_consistent(rows, summary)
        r.check("删除", ok, f"{d[0]} {d[1]} 移除={not has(rows, d)}，剩 {len(rows)} 行，合计 {summary['text']}")
        return [(x["id"], x["glaze"], x["qty"]) for x in rows]

    def check_f4(self) -> None:
        r = self.results["F4"]
        page = self.page

        def snapshot(p):
            return (
                [(x["id"], x["glaze"], x["qty"], x["line"], x["qtyText"]) for x in self.cart_rows(p)],
                self.cart_summary(p),
                int(p.get_attribute("#cart-count", "data-count")),
                p.evaluate("() => localStorage.getItem(window.Cart.STORAGE_KEY)"),
            )

        before = snapshot(page)
        page.reload(wait_until="load")
        after = snapshot(page)
        reopened = self.context.new_page()
        reopened.goto(self.base + "cart.html", wait_until="load")
        again = snapshot(reopened)
        reopened.close()
        ok = bool(before[0]) and before == after == again and before[3] not in (None, "[]")
        r.check(
            "刷新与重开", ok,
            f"{len(before[0])} 行数量、合计 {before[1]['text']}、角标 {before[2]} 在刷新后和重新打开后都一致"
            if ok else f"刷新前 {before[:3]}；刷新后 {after[:3]}；重新打开 {again[:3]}",
        )

    def check_f5(self, items: list) -> None:
        r = self.results["F5"]
        page = self.page
        total = sum(price_of(pid, glaze) * qty for pid, glaze, qty in items)

        def expected_lines() -> list:
            out = []
            for pid, glaze, qty in items:
                name = variants_of(pid)[0]["name"]
                out.append([f"{name} · {glaze} × {qty}", yuan(price_of(pid, glaze) * qty)])
            return out

        def read_lines(selector: str) -> list:
            return page.evaluate(
                "(sel) => [...document.querySelectorAll(sel)].map(li => [...li.children].map(span => span.textContent.trim()))",
                selector,
            )

        def errors() -> list:
            return page.evaluate("""() => ['name', 'phone', 'address'].map(key => {
                const el = document.getElementById('error-' + key);
                return { key, hidden: el.hidden, text: el.textContent.trim() };
            })""")

        def confirmed() -> bool:
            return page.evaluate("() => document.getElementById('order-confirmation').getClientRects().length > 0")

        def submit(name: str, phone: str, address: str) -> tuple:
            if confirmed():  # 上一条不合规输入没被拦下、订单已提交：表单不在了，后面的输入无法再测
                return None, True
            page.fill("#field-name", name)
            page.fill("#field-phone", phone)
            page.fill("#field-address", address)
            page.click("#submit-order")
            return {x["key"]: x["hidden"] for x in errors()}, confirmed()

        lines = read_lines("#summary-items li")
        total_el = page.evaluate("""() => {
            const el = document.getElementById('checkout-total');
            return { text: el.textContent.trim(), cents: Number(el.dataset.cents) };
        }""")
        ok = lines == expected_lines() and total_el["text"] == yuan(total) and total_el["cents"] == total
        r.check(
            "订单摘要", ok,
            f"明细 {len(lines)} 行逐行一致={lines == expected_lines()}，合计 {total_el['text']}（应为 {yuan(total)}）",
        )

        page.click("#submit-order")
        e = errors()
        ok = all(not x["hidden"] and x["text"] for x in e) and not confirmed()
        r.check("空表单", ok, "、".join(f'{x["key"]}「{x["text"]}」' for x in e) + f"，订单确认未出现={not confirmed()}")

        address = "浙江省杭州市西湖区示例路 1 号"
        stopped = "表单已提交（上一条不合规输入没有被拦下），本项未执行"

        def boundary(label, name, phone, addr, want_hidden, ok_text):
            hidden, conf = submit(name, phone, addr)
            ok = hidden == want_hidden and not conf
            r.check(label, ok, ok_text if ok else (stopped if hidden is None else f"报错状态 {hidden}，订单确认出现={conf}"))

        # 姓名边界：手机号保持不合规，避免提交成功
        boundary("姓名 1 字", "林", "12345", address, {"name": False, "phone": False, "address": True}, "姓名报错")
        boundary("姓名 2 字", "林小", "12345", address, {"name": True, "phone": False, "address": True}, "姓名通过，手机号报错")
        boundary("姓名 20 字", "林" * 20, "12345", address, {"name": True, "phone": False, "address": True}, "姓名通过，手机号报错")
        boundary("姓名 21 字", "林" * 21, "12345", address, {"name": False, "phone": False, "address": True}, "姓名报错")
        # 手机号边界
        for label, phone in (
            ("手机号第二位为 0", "10000000000"),
            ("手机号第二位为 2", "12345678901"),
            ("手机号 10 位", "1380000000"),
            ("手机号 12 位", "138000000000"),
        ):
            boundary(label, "林小满", phone, address, {"name": True, "phone": False, "address": True}, f"{phone} 报错，订单确认未出现")
        boundary("手机号第二位为 9", "林小满", "19000000000", "短", {"name": True, "phone": True, "address": False}, "19000000000 手机号通过，地址报错")

        if confirmed():
            r.check("合规提交", False, stopped)
        else:
            page.fill("#field-phone", "13800000000")
            page.fill("#field-address", address)
            page.click("#submit-order")
            c = page.evaluate("""() => ({
                visible: document.getElementById('order-confirmation').getClientRects().length > 0,
                formVisible: document.getElementById('checkout-form').getClientRects().length > 0,
                number: document.getElementById('order-number').textContent.trim(),
                recipient: document.getElementById('order-recipient').textContent.trim(),
                items: [...document.querySelectorAll('#order-items li')].map(li => [...li.children].map(span => span.textContent.trim())),
                total: document.getElementById('order-total').textContent.trim(),
                badge: document.getElementById('cart-count').dataset.count,
                storage: localStorage.getItem(window.Cart.STORAGE_KEY)
            })""")
            ok = c["visible"] and not c["formVisible"] and re.fullmatch(r"YA\d{8}-\d{4}", c["number"]) \
                and all(part in c["recipient"] for part in ("林小满", "13800000000", "示例路")) \
                and c["items"] == expected_lines() and c["total"] == yuan(total) \
                and c["badge"] == "0" and c["storage"] == "[]"
            r.check(
                "合规提交", ok,
                f'订单号 {c["number"]}，明细 {len(c["items"])} 行逐行一致={c["items"] == expected_lines()}，'
                f'合计 {c["total"]}，角标 {c["badge"]}，localStorage={c["storage"]}',
            )

    # ---- 定量 ----

    def check_q1(self) -> None:
        r = self.results["Q1"]
        rows = self.cart_rows()
        summary = self.cart_summary()
        expected_total = 0
        parts = []
        rows_ok = bool(rows)
        for x in rows:
            unit = price_of(x["id"], x["glaze"])
            if x["price"] != unit or x["line"] != unit * x["qty"] or x["lineText"] != yuan(unit * x["qty"]):
                rows_ok = False
            expected_total += unit * x["qty"]
            parts.append(f'{x["id"]} {x["glaze"]} {unit}×{x["qty"]}')
        ok = rows_ok and summary["cents"] == expected_total and summary["text"] == yuan(expected_total)
        r.check("合计", ok, " + ".join(parts) + f" = {expected_total} 分，页面合计 {summary['text']}")

    def check_q2(self, index_images: dict) -> None:
        r = self.results["Q2"]
        expected = [
            {
                "product_id": row["product_id"],
                "name": row["name"],
                "category": row["category"],
                "glaze": row["glaze"],
                "price_cents": int(row["price_cents"]),
            }
            for row in ROWS
        ]
        pages_ok = []
        for file, _ in PAGES:
            got = self.page_variants.get(file)
            ok = isinstance(got, list) and len(got) == len(expected) and all(
                set(g.keys()) == set(CSV_FIELDS) and all(g[k] == e[k] for k in CSV_FIELDS)
                for g, e in zip(got, expected)
            )
            pages_ok.append((file, ok))
        ok_pages = sum(1 for _, ok in pages_ok if ok)
        r.check("规格行", ok_pages == len(PAGES), f"{ok_pages}/{len(PAGES)} 页各 {len(expected)} 行与 catalog.csv 逐行一致")

        same = 0
        prefix = "data:image/svg+xml;charset=utf-8,"
        for pid, src in index_images.items():
            if not src.startswith(prefix):
                continue
            svg = unquote(src[len(prefix):])
            path = IMAGES / f"{pid}.svg"
            if path.is_file() and svg.encode("utf-8") == path.read_bytes().replace(b"\r\n", b"\n"):  # 容忍 Git 的 CRLF 转换
                same += 1
        r.check("首页主图", same == 24 and len(index_images) == 24, f"{same}/24 张与 02-inputs/images/ 逐字节一致")

    def check_q3(self) -> None:
        r = self.results["Q3"]
        readme = read_text(REF / "README.md")
        commands = ["python -m http.server 4173 --directory 03-reference", "python 04-rubric/check.py"]
        lack = [c for c in commands if c not in readme]
        if "双击" not in readme or "index.html" not in readme:
            lack.append("双击 index.html")
        r.check("README 命令", not lack, "、".join(lack) or "两条启动命令与判定命令都在")
        r.check("四页打开", len(self.opened) == len(PAGES), f"{len(self.opened)}/{len(PAGES)}")
        bad_links = []
        link_count = 0
        for file, _ in PAGES:
            hrefs = self.page_links.get(file) or []
            link_count += len(hrefs)
            for href in hrefs:
                target = href.split("?")[0].split("#")[0]
                if "://" in href or href.startswith(("/", "#")) or target not in PAGE_FILES:
                    bad_links.append(f"{file} → {href}")
        r.check("页面链接", not bad_links and link_count > 0, "、".join(bad_links) or f"{link_count} 个链接都是相对链接且指向四页之一")
        r.check(
            "控制台 error", not self.console_errors,
            f"{len(self.console_errors)} 个" + ("：" + " | ".join(self.console_errors[:3]) if self.console_errors else ""),
        )
        external = self.external_requests()
        r.check(
            "外部请求", not external,
            f"{len(external)} 个" + ("：" + " | ".join(external[:3]) if external else f"（共 {len(self.requests)} 个请求，全部发往本地）"),
        )

    # ---- 流程 ----

    def step(self, cid, fn, *args):
        self.current = cid
        try:
            return fn(*args)
        finally:
            self.current = None

    def run(self) -> list:
        self.current = None
        try:
            self.goto("index.html")
            self.step("V1", self.check_v1, "index.html")
            self.step("V2", self.check_v2, "index.html")
            self.step("V3", self.check_v3, "index.html")
            index_images = self.page.evaluate("""() => Object.fromEntries(
                [...document.querySelectorAll('.product-card')].map(el => [el.dataset.productId, el.querySelector('img').getAttribute('src')]))""")
            self.step("F1", self.check_f1)

            self.goto("cart.html")
            self.step("V1", self.check_v1, "cart.html")
            self.step("V2", self.check_v2, "cart.html")
            self.step("F3", self.check_f3_empty)

            self.step("F2", self.check_f2_catalog)

            self.goto("product.html", "?id=P01")
            self.step("V1", self.check_v1, "product.html")
            self.step("V2", self.check_v2, "product.html")
            self.step("V3", self.check_v3, "product.html")
            self.step("F2", self.check_f2_p01)
            self.step("V3", self.check_v3, "product.html", "product.html（切换釉色后）")

            self.goto("product.html", "?id=P04")
            self.step("F2", self.check_f2_sold_out)

            items = [("P01", variants_of("P01")[1]["glaze"], 1)]
            items.append(self.add_to_cart("P02", 1, 3))
            items.append(self.add_to_cart("P13", 0, 1))
            items.append(self.add_to_cart("P19", 0, 99))

            self.goto("cart.html")
            self.step("V1", self.check_v1, "cart.html（有商品）")
            self.step("V2", self.check_v2, "cart.html（有商品）")
            self.step("V3", self.check_v3, "cart.html")
            remaining = self.step("F3", self.check_f3_filled, items)
            self.step("Q1", self.check_q1)
            self.step("F4", self.check_f4)

            self.goto("checkout.html")
            self.step("V1", self.check_v1, "checkout.html")
            self.step("V2", self.check_v2, "checkout.html")
            self.step("V3", self.check_v3, "checkout.html")
            self.step("F5", self.check_f5, remaining)
            self.step("V1", self.check_v1, "checkout.html（订单确认后）")

            self.step("Q2", self.check_q2, index_images)
            self.step("Q3", self.check_q3)
        except Exception as exc:  # 流程中断：正在执行的判据记为失败，未执行的判据标出中断原因
            message = f"{type(exc).__name__}: {exc}"
            if self.current:
                self.results[self.current].fail(message)
            for r in self.results.values():
                if not r.parts:
                    r.fail("流程中断：" + message)
        finally:
            self.context.close()
        return [r.line(f"[{self.tag}] ") for r in self.results.values()]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002
        pass


def start_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    except Exception:
        pass

    print("check.py · 手作陶瓷器具电商店铺 · 判定开始（视口 1280×800，页面类判据 file:// 与 http:// 各跑一遍）")
    lines = []
    for cid, name, fn in STATIC_CHECKS:
        try:
            r = fn()
        except Exception as exc:
            r = Result(cid, name)
            r.fail(f"{type(exc).__name__}: {exc}")
        lines.append(r.line())

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        for line in lines:
            print(line)
        print("未安装 Playwright，页面类判据没有执行。安装：pip install playwright && playwright install chromium")
        return 2

    brief = parse_brief()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            lines += Mode(browser, REF.as_uri().rstrip("/") + "/", "file://", brief).run()
            server = start_server(REF)
            try:
                port = server.server_address[1]
                lines += Mode(browser, f"http://127.0.0.1:{port}/", "http://", brief).run()
            finally:
                server.shutdown()
                server.server_close()
        finally:
            browser.close()

    for line in lines:
        print(line)
    passed = sum(1 for line in lines if line.startswith("PASS"))
    total = len(lines)
    print(f"合计 {passed}/{total} 项通过（交付完整性 6 项 + 11 条判据 × 2 种启动方式）")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
