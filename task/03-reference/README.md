# 参考成品 · 釉岸手作陶瓷四页站点

零构建、零外链的静态站点：首页、商品详情、购物车、结算。用浏览器直接打开就能运行。

## 文件

| 文件 | 作用 |
| --- | --- |
| `index.html` | 首页：全部商品与分类筛选 |
| `product.html` | 商品详情：选釉色、填数量、加入购物车 |
| `cart.html` | 购物车：数量增减、小计与合计，localStorage 持久化 |
| `checkout.html` | 结算：表单校验，订单确认显示在本页 |
| `assets/site.css` | 四页共用的样式（色板与字号取自需求原文的品牌规范） |
| `assets/catalog.js` | 商品数据，由 `tools/gen_assets.py` 从 `02-inputs/catalog.csv` 生成 |
| `assets/cart.js` | 购物车状态、金额格式化与顶部角标 |

## 启动

新建一个空目录，把仓库克隆进去后，在 `task/` 目录下任选一种方式：

1. 双击 `03-reference/index.html`（file:// 方式）。
2. 执行 `python -m http.server 4173 --directory 03-reference`，然后打开 <http://127.0.0.1:4173/index.html>。

不需要安装依赖、不需要构建、不需要联网。页面之间用相对链接互相跳转，商品主图、品牌标记（印章）和首页主视觉图都以 data URI 嵌在 `assets/catalog.js` 里。

## 判定

在 `task/` 目录下执行：

    python 04-rubric/check.py

需要 Python 3 和 Playwright（含 Chromium）：`pip install playwright`、`playwright install chromium`；缺依赖时脚本以退出码 2 结束并打印安装命令。脚本逐条打印 `PASS|FAIL  判据编号  判据名  实测值`，全部通过时退出码为 0。判定标准见 `04-rubric/rubric.md`。

## 重新生成素材

改动 `tools/gen_assets.py` 的固定参数后，执行 `python tools/gen_assets.py` 重新生成 `02-inputs/` 下的素材和 `assets/catalog.js`。生成结果与参数一一对应，重复运行得到相同的文件。
