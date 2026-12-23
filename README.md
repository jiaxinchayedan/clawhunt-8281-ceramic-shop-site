# 手作陶瓷器具电商店铺 · Visual Coding 网站开发题（中等）

一单一道题：自拟委托「釉岸手作陶瓷」的四页电商店铺（首页、商品详情、购物车、结算），含原始需求、输入素材、参考成品和验收 rubric。

## 目录

| 路径 | 内容 |
| --- | --- |
| `task/01-brief/需求原文.md` | 原始需求：品牌规范与 R1–R8 |
| `task/02-inputs/` | 输入素材：catalog.csv、24 张 SVG 主图、两张参考图 |
| `task/03-reference/` | 参考成品：四页站点与构建、启动说明 |
| `task/04-rubric/` | 验收 rubric（rubric.md）与判定脚本（check.py） |
| `task/05-licenses/来源与授权.md` | 素材来源与授权 |
| `task/tools/gen_assets.py` | 素材与 catalog.js 的生成脚本 |

## 运行

在 `task/` 目录下双击 `03-reference/index.html`，或执行：

    python -m http.server 4173 --directory 03-reference

然后打开 <http://127.0.0.1:4173/index.html>。不需要构建，也不需要联网。

## 判定

在 `task/` 目录下执行（需要 Python 3 和 Playwright：`pip install playwright`、`playwright install chromium`）：

    python 04-rubric/check.py

每行输出 `PASS|FAIL  判据编号  判据名  实测值`；全部通过时退出码为 0。

## 说明

品牌名、商品名、价格与订单均为虚构；本需求为自拟委托，不是真实委托脱敏。
