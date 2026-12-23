/* 由 tools/gen_assets.py 依据 02-inputs/catalog.csv 生成，请勿手改。 */
(function (global) {
  "use strict";

  var GLAZES = {
    "月白": {"body": "#E4EAEC", "shade": "#B9C6CC", "light": "#FBFCFD", "speckle": false},
    "天青": {"body": "#8DB6C2", "shade": "#5B8796", "light": "#C6DEE5", "speckle": false},
    "粉青": {"body": "#A6CAB6", "shade": "#76A38D", "light": "#D5E9DE", "speckle": false},
    "霁红": {"body": "#A5302A", "shade": "#761D19", "light": "#D36A60", "speckle": false},
    "乌金": {"body": "#2F2B29", "shade": "#161413", "light": "#5D5753", "speckle": false},
    "茶叶末": {"body": "#6C6B3B", "shade": "#484726", "light": "#97955E", "speckle": false},
    "窑变": {"body": "#4E5E8B", "shade": "#2C3759", "light": "#93A4CB", "speckle": false},
    "米黄": {"body": "#E5D2A7", "shade": "#BFA775", "light": "#F6ECD3", "speckle": false},
    "芝麻釉": {"body": "#D8CCB7", "shade": "#AE9F85", "light": "#F0E8D9", "speckle": true},
    "铁锈": {"body": "#98492A", "shade": "#6B2F14", "light": "#C97C4C", "speckle": false},
    "柿红": {"body": "#C6542B", "shade": "#933819", "light": "#E68B63", "speckle": false},
    "灰青": {"body": "#99A29D", "shade": "#707974", "light": "#C7CFCB", "speckle": false}
  };

  var PRODUCTS = [
    {
      "product_id": "P01",
      "name": "手捏马克杯",
      "category": "杯",
      "image": "P01.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p01-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p01-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p01-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p01-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p01-b\" d=\"M102,126C101.7,136.7 99.4,171.2 100,190C100.6,208.8 104,228 105.5,238.6C107,249.3 108.4,251.4 109,254A51,8.2 0 0 0 211,254C211.6,251.4 213,249.3 214.5,238.6C216,228 219.4,208.8 220,190C220.6,171.2 218.3,136.7 218,126A58,9.3 0 0 0 102,126Z\"/><clipPath id=\"p01-c\"><use href=\"#p01-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p01-bg)\"/><ellipse cx=\"160\" cy=\"256.8\" rx=\"57.1\" ry=\"11\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M210,156C264,150 264,226 208,218\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"14\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M210,156C264,150 264,226 208,218\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p01-b\" fill=\"url(#p01-g)\"/><use href=\"#p01-b\" fill=\"url(#p01-v)\"/><g clip-path=\"url(#p01-c)\">%SPECKLE%<path d=\"M123.6,146.5C123.6,148.7 123.5,155.4 123.4,159.9C123.3,164.4 123.2,168.9 123.1,173.4C123,177.8 122.8,182.3 122.9,186.8C122.9,191.3 123.4,198 123.5,200.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"126\" rx=\"58\" ry=\"9.3\" fill=\"url(#p01-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "天青", "price_cents": 12800, "sold_out": false},
        {"glaze": "月白", "price_cents": 12800, "sold_out": false}
      ]
    },
    {
      "product_id": "P02",
      "name": "拉坯茶杯",
      "category": "杯",
      "image": "P02.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p02-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p02-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p02-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p02-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p02-b\" d=\"M106,150C106.5,156.9 106.7,177.4 109,191.4C111.3,205.4 116.2,225.6 120,234C123.8,242.4 130,239 132,242C134,245 132,250.3 132,252A28,4.5 0 0 0 188,252C188,250.3 186,245 188,242C190,239 196.2,242.4 200,234C203.8,225.6 208.7,205.4 211,191.4C213.3,177.4 213.5,156.9 214,150A54,8.6 0 0 0 106,150Z\"/><clipPath id=\"p02-c\"><use href=\"#p02-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p02-bg)\"/><ellipse cx=\"160\" cy=\"254.2\" rx=\"48.6\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p02-b\" fill=\"url(#p02-g)\"/><use href=\"#p02-b\" fill=\"url(#p02-v)\"/><g clip-path=\"url(#p02-c)\">%SPECKLE%<path d=\"M127.3,166.3C127.3,168.1 127.6,173.5 127.7,177C127.9,180.6 127.9,184.2 128.2,187.7C128.5,191.3 129,194.9 129.5,198.4C130,202 130.9,207.4 131.2,209.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M132,245L132,252A28,4.5 0 0 0 188,252L188,245A28,4.5 0 0 1 132,245Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"150\" rx=\"54\" ry=\"8.6\" fill=\"url(#p02-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "<g fill=\"%SHADE%\" fill-opacity=\"0.6\"><circle cx=\"174.9\" cy=\"172.3\" r=\"2.2\"/><circle cx=\"261.2\" cy=\"249.8\" r=\"1.7\"/><circle cx=\"85.9\" cy=\"246.9\" r=\"1\"/><circle cx=\"205.8\" cy=\"172.8\" r=\"2.3\"/><circle cx=\"204.2\" cy=\"146.1\" r=\"2.2\"/><circle cx=\"219.4\" cy=\"179.5\" r=\"1.1\"/><circle cx=\"112.6\" cy=\"185.3\" r=\"2\"/><circle cx=\"80\" cy=\"180.4\" r=\"2.1\"/><circle cx=\"201\" cy=\"127.6\" r=\"1\"/><circle cx=\"237\" cy=\"140.1\" r=\"1.1\"/><circle cx=\"193.4\" cy=\"198.4\" r=\"1\"/><circle cx=\"218.1\" cy=\"174.2\" r=\"2.3\"/><circle cx=\"208.5\" cy=\"242.2\" r=\"1.2\"/><circle cx=\"244.2\" cy=\"155.7\" r=\"1.3\"/><circle cx=\"82.2\" cy=\"113.2\" r=\"2\"/><circle cx=\"235.9\" cy=\"162.2\" r=\"1.3\"/><circle cx=\"71\" cy=\"226.8\" r=\"2.2\"/><circle cx=\"136.2\" cy=\"212.9\" r=\"1.9\"/><circle cx=\"101.8\" cy=\"201.9\" r=\"1.6\"/><circle cx=\"229.8\" cy=\"239.9\" r=\"2.3\"/><circle cx=\"94.4\" cy=\"184.7\" r=\"1.6\"/><circle cx=\"122.9\" cy=\"115.2\" r=\"1.3\"/><circle cx=\"81.4\" cy=\"203.8\" r=\"1\"/><circle cx=\"259.7\" cy=\"119.9\" r=\"1.7\"/><circle cx=\"246.2\" cy=\"119.2\" r=\"1\"/><circle cx=\"159.5\" cy=\"200.2\" r=\"2.1\"/><circle cx=\"190.8\" cy=\"196.6\" r=\"1\"/><circle cx=\"155.2\" cy=\"235.4\" r=\"2.3\"/><circle cx=\"139.8\" cy=\"177.4\" r=\"1.8\"/><circle cx=\"127.6\" cy=\"230.7\" r=\"1.5\"/><circle cx=\"162.8\" cy=\"99.7\" r=\"1.6\"/><circle cx=\"256.9\" cy=\"116.1\" r=\"1.3\"/><circle cx=\"222.6\" cy=\"219\" r=\"1.2\"/><circle cx=\"231.6\" cy=\"237.1\" r=\"1.9\"/><circle cx=\"171.3\" cy=\"175\" r=\"1.4\"/><circle cx=\"142.1\" cy=\"99.5\" r=\"1.7\"/></g>",
      "variants": [
        {"glaze": "粉青", "price_cents": 9800, "sold_out": false},
        {"glaze": "芝麻釉", "price_cents": 9800, "sold_out": false}
      ]
    },
    {
      "product_id": "P03",
      "name": "高足品茗杯",
      "category": "杯",
      "image": "P03.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p03-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p03-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p03-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p03-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p03-b\" d=\"M110,150C110.5,156.3 110.7,175.1 113,187.8C115.3,200.5 120.2,218.3 124,226C127.8,233.7 134,229.7 136,234C138,238.3 136,249 136,252A24,3.8 0 0 0 184,252C184,249 182,238.3 184,234C186,229.7 192.2,233.7 196,226C199.8,218.3 204.7,200.5 207,187.8C209.3,175.1 209.5,156.3 210,150A50,8 0 0 0 110,150Z\"/><clipPath id=\"p03-c\"><use href=\"#p03-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p03-bg)\"/><ellipse cx=\"160\" cy=\"254.2\" rx=\"45\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p03-b\" fill=\"url(#p03-g)\"/><use href=\"#p03-b\" fill=\"url(#p03-v)\"/><g clip-path=\"url(#p03-c)\">%SPECKLE%<path d=\"M129.8,166.3C129.9,168.1 130.2,173.5 130.3,177C130.5,180.6 130.5,184.2 130.9,187.7C131.3,191.3 132.1,194.9 132.8,198.4C133.4,202 134.4,207.4 134.7,209.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M136,245L136,252A24,3.8 0 0 0 184,252L184,245A24,3.8 0 0 1 136,245Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"150\" rx=\"50\" ry=\"8\" fill=\"url(#p03-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "乌金", "price_cents": 8800, "sold_out": false},
        {"glaze": "窑变", "price_cents": 9800, "sold_out": false}
      ]
    },
    {
      "product_id": "P04",
      "name": "咖啡拿铁杯",
      "category": "杯",
      "image": "P04.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p04-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p04-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p04-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p04-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p04-b\" d=\"M110,126C109.7,137.7 107,175.5 108,196C109,216.5 113.7,237.5 116,249.2C118.3,260.9 121,263.2 122,266A38,6.1 0 0 0 198,266C199,263.2 201.7,260.9 204,249.2C206.3,237.5 211,216.5 212,196C213,175.5 210.3,137.7 210,126A50,8 0 0 0 110,126Z\"/><clipPath id=\"p04-c\"><use href=\"#p04-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p04-bg)\"/><ellipse cx=\"160\" cy=\"268.2\" rx=\"46.8\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M202,156C254,150 254,238 200,230\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"14\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M202,156C254,150 254,238 200,230\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p04-b\" fill=\"url(#p04-g)\"/><use href=\"#p04-b\" fill=\"url(#p04-v)\"/><g clip-path=\"url(#p04-c)\">%SPECKLE%<path d=\"M128.6,148.4C128.6,150.8 128.4,158.2 128.3,163.1C128.3,168 128.2,172.9 128.1,177.8C128,182.7 127.7,187.6 127.8,192.5C127.9,197.4 128.6,204.8 128.8,207.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"126\" rx=\"50\" ry=\"8\" fill=\"url(#p04-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "霁红", "price_cents": 13800, "sold_out": false},
        {"glaze": "米黄", "price_cents": 0, "sold_out": true}
      ]
    },
    {
      "product_id": "P05",
      "name": "直筒水杯",
      "category": "杯",
      "image": "P05.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p05-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p05-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p05-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p05-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p05-b\" d=\"M116,104C115.8,117.8 114.7,163.5 115,186.5C115.3,209.5 117.2,230.8 118,242C118.8,253.2 119.7,252 120,254A40,6.4 0 0 0 200,254C200.3,252 201.2,253.2 202,242C202.8,230.8 204.7,209.5 205,186.5C205.3,163.5 204.2,117.8 204,104A44,7 0 0 0 116,104Z\"/><clipPath id=\"p05-c\"><use href=\"#p05-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p05-bg)\"/><ellipse cx=\"160\" cy=\"256.2\" rx=\"44.8\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p05-b\" fill=\"url(#p05-g)\"/><use href=\"#p05-b\" fill=\"url(#p05-v)\"/><g clip-path=\"url(#p05-c)\">%SPECKLE%<path d=\"M132.5,128C132.5,130.6 132.5,138.5 132.4,143.8C132.4,149 132.3,154.2 132.3,159.5C132.3,164.8 132.2,170 132.2,175.2C132.2,180.5 132.2,188.4 132.3,191\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"104\" rx=\"44\" ry=\"7\" fill=\"url(#p05-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "茶叶末", "price_cents": 7800, "sold_out": false},
        {"glaze": "天青", "price_cents": 7800, "sold_out": false}
      ]
    },
    {
      "product_id": "P06",
      "name": "敞口茶盏",
      "category": "杯",
      "image": "P06.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p06-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p06-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p06-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p06-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p06-b\" d=\"M94,150C94.5,155.2 92.3,171.2 97,181.5C101.7,191.8 115.8,205.6 122,212C128.2,218.4 132,217.3 134,220C136,222.7 134,226.7 134,228A26,4.2 0 0 0 186,228C186,226.7 184,222.7 186,220C188,217.3 191.8,218.4 198,212C204.2,205.6 218.3,191.8 223,181.5C227.7,171.2 225.5,155.2 226,150A66,10.6 0 0 0 94,150Z\"/><clipPath id=\"p06-c\"><use href=\"#p06-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p06-bg)\"/><ellipse cx=\"160\" cy=\"230.2\" rx=\"59.4\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p06-b\" fill=\"url(#p06-g)\"/><use href=\"#p06-b\" fill=\"url(#p06-v)\"/><g clip-path=\"url(#p06-c)\">%SPECKLE%<path d=\"M119.8,162.5C119.9,163.8 120.1,167.9 120.3,170.7C120.5,173.4 120.2,176.1 120.8,178.9C121.4,181.6 122.6,184.3 123.8,187.1C125,189.8 127.2,193.9 127.9,195.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M134,221L134,228A26,4.2 0 0 0 186,228L186,221A26,4.2 0 0 1 134,221Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"150\" rx=\"66\" ry=\"10.6\" fill=\"url(#p06-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "铁锈", "price_cents": 6800, "sold_out": false},
        {"glaze": "灰青", "price_cents": 6800, "sold_out": false}
      ]
    },
    {
      "product_id": "P07",
      "name": "饭碗",
      "category": "碗",
      "image": "P07.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p07-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p07-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p07-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p07-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p07-b\" d=\"M72,166C73,172 73,191 78,202C83,213 94.3,224.7 102,232C109.7,239.3 120.3,241.7 124,246C127.7,250.3 124,256 124,258A36,5.8 0 0 0 196,258C196,256 192.3,250.3 196,246C199.7,241.7 210.3,239.3 218,232C225.7,224.7 237,213 242,202C247,191 247,172 248,166A88,14.1 0 0 0 72,166Z\"/><clipPath id=\"p07-c\"><use href=\"#p07-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p07-bg)\"/><ellipse cx=\"160\" cy=\"260.2\" rx=\"79.2\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p07-b\" fill=\"url(#p07-g)\"/><use href=\"#p07-b\" fill=\"url(#p07-v)\"/><g clip-path=\"url(#p07-c)\">%SPECKLE%<path d=\"M107,180.7C107.1,182.3 107.6,187.2 108,190.4C108.3,193.6 108.1,196.8 109,200C109.8,203.3 111.5,206.5 113,209.7C114.4,212.9 117,217.8 117.8,219.4\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M124,251L124,258A36,5.8 0 0 0 196,258L196,251A36,5.8 0 0 1 124,251Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"166\" rx=\"88\" ry=\"14.1\" fill=\"url(#p07-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "月白", "price_cents": 8800, "sold_out": false},
        {"glaze": "粉青", "price_cents": 8800, "sold_out": false}
      ]
    },
    {
      "product_id": "P08",
      "name": "汤碗",
      "category": "碗",
      "image": "P08.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p08-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p08-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p08-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p08-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p08-b\" d=\"M80,150C81,157.2 82.3,179.5 86,193.2C89.7,206.9 95.7,223.2 102,232C108.3,240.8 120.3,241.7 124,246C127.7,250.3 124,256 124,258A36,5.8 0 0 0 196,258C196,256 192.3,250.3 196,246C199.7,241.7 211.7,240.8 218,232C224.3,223.2 230.3,206.9 234,193.2C237.7,179.5 239,157.2 240,150A80,12.8 0 0 0 80,150Z\"/><clipPath id=\"p08-c\"><use href=\"#p08-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p08-bg)\"/><ellipse cx=\"160\" cy=\"260.2\" rx=\"72\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p08-b\" fill=\"url(#p08-g)\"/><use href=\"#p08-b\" fill=\"url(#p08-v)\"/><g clip-path=\"url(#p08-c)\">%SPECKLE%<path d=\"M111.9,167.3C112.1,169.2 112.5,174.8 112.9,178.6C113.2,182.4 113.3,186.2 113.8,190C114.4,193.7 115.3,197.5 116.2,201.3C117.1,205.1 118.6,210.8 119.1,212.6\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M124,251L124,258A36,5.8 0 0 0 196,258L196,251A36,5.8 0 0 1 124,251Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"150\" rx=\"80\" ry=\"12.8\" fill=\"url(#p08-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "米黄", "price_cents": 12800, "sold_out": false},
        {"glaze": "窑变", "price_cents": 13800, "sold_out": false}
      ]
    },
    {
      "product_id": "P09",
      "name": "面碗",
      "category": "碗",
      "image": "P09.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p09-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p09-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p09-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p09-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p09-b\" d=\"M58,172C59,177.6 56.7,195.3 64,205.3C71.3,215.3 92,225.2 102,232C112,238.8 120.3,241.7 124,246C127.7,250.3 124,256 124,258A36,5.8 0 0 0 196,258C196,256 192.3,250.3 196,246C199.7,241.7 208,238.8 218,232C228,225.2 248.7,215.3 256,205.3C263.3,195.3 261,177.6 262,172A102,16.3 0 0 0 58,172Z\"/><clipPath id=\"p09-c\"><use href=\"#p09-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p09-bg)\"/><ellipse cx=\"160\" cy=\"260.2\" rx=\"91.8\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p09-b\" fill=\"url(#p09-g)\"/><use href=\"#p09-b\" fill=\"url(#p09-v)\"/><g clip-path=\"url(#p09-c)\">%SPECKLE%<path d=\"M98.3,185.8C98.5,187.3 99,191.8 99.3,194.8C99.6,197.8 99,200.8 100.3,203.8C101.6,206.8 104.7,209.8 107.1,212.8C109.6,215.9 113.8,220.4 115.1,221.9\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M124,251L124,258A36,5.8 0 0 0 196,258L196,251A36,5.8 0 0 1 124,251Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"172\" rx=\"102\" ry=\"16.3\" fill=\"url(#p09-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "灰青", "price_cents": 15800, "sold_out": false},
        {"glaze": "柿红", "price_cents": 0, "sold_out": true}
      ]
    },
    {
      "product_id": "P10",
      "name": "斗笠碗",
      "category": "碗",
      "image": "P10.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p10-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p10-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p10-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p10-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p10-b\" d=\"M56,152C61.3,160 76.7,185.7 88,200C99.3,214.3 116.7,230.3 124,238C131.3,245.7 130.7,243 132,246C133.3,249 132,254.3 132,256A28,4.5 0 0 0 188,256C188,254.3 186.7,249 188,246C189.3,243 188.7,245.7 196,238C203.3,230.3 220.7,214.3 232,200C243.3,185.7 258.7,160 264,152A104,16.6 0 0 0 56,152Z\"/><clipPath id=\"p10-c\"><use href=\"#p10-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p10-bg)\"/><ellipse cx=\"160\" cy=\"258.2\" rx=\"93.6\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p10-b\" fill=\"url(#p10-g)\"/><use href=\"#p10-b\" fill=\"url(#p10-v)\"/><g clip-path=\"url(#p10-c)\">%SPECKLE%<path d=\"M102.4,168.6C103.2,170.5 105.4,175.9 106.9,179.6C108.4,183.2 109.9,186.8 111.4,190.5C113,194.1 114.3,197.8 116.2,201.4C118,205 121.5,210.5 122.6,212.3\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M132,249L132,256A28,4.5 0 0 0 188,256L188,249A28,4.5 0 0 1 132,249Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"152\" rx=\"104\" ry=\"16.6\" fill=\"url(#p10-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "天青", "price_cents": 11800, "sold_out": false},
        {"glaze": "乌金", "price_cents": 11800, "sold_out": false}
      ]
    },
    {
      "product_id": "P11",
      "name": "粥碗",
      "category": "碗",
      "image": "P11.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p11-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p11-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p11-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p11-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p11-b\" d=\"M90,180C91,184.9 93,201 96,209.7C99,218.4 102.3,225.9 108,232C113.7,238.1 126.3,241.7 130,246C133.7,250.3 130,256 130,258A30,4.8 0 0 0 190,258C190,256 186.3,250.3 190,246C193.7,241.7 206.3,238.1 212,232C217.7,225.9 221,218.4 224,209.7C227,201 229,184.9 230,180A70,11.2 0 0 0 90,180Z\"/><clipPath id=\"p11-c\"><use href=\"#p11-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p11-bg)\"/><ellipse cx=\"160\" cy=\"260.2\" rx=\"63\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p11-b\" fill=\"url(#p11-g)\"/><use href=\"#p11-b\" fill=\"url(#p11-v)\"/><g clip-path=\"url(#p11-c)\">%SPECKLE%<path d=\"M118.2,192.5C118.3,193.8 118.8,197.9 119.2,200.7C119.5,203.4 119.6,206.1 120.2,208.9C120.8,211.6 121.9,214.3 122.8,217.1C123.7,219.8 125,223.9 125.5,225.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M130,251L130,258A30,4.8 0 0 0 190,258L190,251A30,4.8 0 0 1 130,251Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"180\" rx=\"70\" ry=\"11.2\" fill=\"url(#p11-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "<g fill=\"%SHADE%\" fill-opacity=\"0.6\"><circle cx=\"174.9\" cy=\"172.3\" r=\"2.2\"/><circle cx=\"261.2\" cy=\"249.8\" r=\"1.7\"/><circle cx=\"85.9\" cy=\"246.9\" r=\"1\"/><circle cx=\"205.8\" cy=\"172.8\" r=\"2.3\"/><circle cx=\"204.2\" cy=\"146.1\" r=\"2.2\"/><circle cx=\"219.4\" cy=\"179.5\" r=\"1.1\"/><circle cx=\"112.6\" cy=\"185.3\" r=\"2\"/><circle cx=\"80\" cy=\"180.4\" r=\"2.1\"/><circle cx=\"201\" cy=\"127.6\" r=\"1\"/><circle cx=\"237\" cy=\"140.1\" r=\"1.1\"/><circle cx=\"193.4\" cy=\"198.4\" r=\"1\"/><circle cx=\"218.1\" cy=\"174.2\" r=\"2.3\"/><circle cx=\"208.5\" cy=\"242.2\" r=\"1.2\"/><circle cx=\"244.2\" cy=\"155.7\" r=\"1.3\"/><circle cx=\"82.2\" cy=\"113.2\" r=\"2\"/><circle cx=\"235.9\" cy=\"162.2\" r=\"1.3\"/><circle cx=\"71\" cy=\"226.8\" r=\"2.2\"/><circle cx=\"136.2\" cy=\"212.9\" r=\"1.9\"/><circle cx=\"101.8\" cy=\"201.9\" r=\"1.6\"/><circle cx=\"229.8\" cy=\"239.9\" r=\"2.3\"/><circle cx=\"94.4\" cy=\"184.7\" r=\"1.6\"/><circle cx=\"122.9\" cy=\"115.2\" r=\"1.3\"/><circle cx=\"81.4\" cy=\"203.8\" r=\"1\"/><circle cx=\"259.7\" cy=\"119.9\" r=\"1.7\"/><circle cx=\"246.2\" cy=\"119.2\" r=\"1\"/><circle cx=\"159.5\" cy=\"200.2\" r=\"2.1\"/><circle cx=\"190.8\" cy=\"196.6\" r=\"1\"/><circle cx=\"155.2\" cy=\"235.4\" r=\"2.3\"/><circle cx=\"139.8\" cy=\"177.4\" r=\"1.8\"/><circle cx=\"127.6\" cy=\"230.7\" r=\"1.5\"/><circle cx=\"162.8\" cy=\"99.7\" r=\"1.6\"/><circle cx=\"256.9\" cy=\"116.1\" r=\"1.3\"/><circle cx=\"222.6\" cy=\"219\" r=\"1.2\"/><circle cx=\"231.6\" cy=\"237.1\" r=\"1.9\"/><circle cx=\"171.3\" cy=\"175\" r=\"1.4\"/><circle cx=\"142.1\" cy=\"99.5\" r=\"1.7\"/></g>",
      "variants": [
        {"glaze": "芝麻釉", "price_cents": 7800, "sold_out": false},
        {"glaze": "月白", "price_cents": 7800, "sold_out": false}
      ]
    },
    {
      "product_id": "P12",
      "name": "沙拉大碗",
      "category": "碗",
      "image": "P12.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p12-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p12-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p12-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p12-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p12-b\" d=\"M50,158C51,164.6 48.7,185.3 56,197.6C63.3,209.9 84,223.9 94,232C104,240.1 112.3,241.7 116,246C119.7,250.3 116,256 116,258A44,7 0 0 0 204,258C204,256 200.3,250.3 204,246C207.7,241.7 216,240.1 226,232C236,223.9 256.7,209.9 264,197.6C271.3,185.3 269,164.6 270,158A110,17.6 0 0 0 50,158Z\"/><clipPath id=\"p12-c\"><use href=\"#p12-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p12-bg)\"/><ellipse cx=\"160\" cy=\"260.4\" rx=\"99\" ry=\"9.5\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p12-b\" fill=\"url(#p12-g)\"/><use href=\"#p12-b\" fill=\"url(#p12-v)\"/><g clip-path=\"url(#p12-c)\">%SPECKLE%<path d=\"M93.3,174C93.5,175.8 94,181 94.3,184.5C94.6,188 94.2,191.5 95.3,195C96.4,198.5 98.8,202 100.9,205.5C103.1,209 106.9,214.2 108.1,216\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M116,251L116,258A44,7 0 0 0 204,258L204,251A44,7 0 0 1 116,251Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"158\" rx=\"110\" ry=\"17.6\" fill=\"url(#p12-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "茶叶末", "price_cents": 19800, "sold_out": false},
        {"glaze": "霁红", "price_cents": 20800, "sold_out": false}
      ]
    },
    {
      "product_id": "P13",
      "name": "餐盘",
      "category": "盘",
      "image": "P13.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p13-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p13-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p13-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p13-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p13-b\" d=\"M42,200C42.3,201.2 40.1,204.7 44,207C47.9,209.3 62,212.8 65.6,214A94.4,28.3 0 0 0 254.4,214C258,212.8 272.1,209.3 276,207C279.9,204.7 277.7,201.2 278,200A118,35.4 0 0 0 42,200Z\"/><clipPath id=\"p13-c\"><use href=\"#p13-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p13-bg)\"/><ellipse cx=\"160\" cy=\"223.6\" rx=\"106.2\" ry=\"38.2\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p13-b\" fill=\"url(#p13-g)\"/><use href=\"#p13-b\" fill=\"url(#p13-v)\"/><g clip-path=\"url(#p13-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"118\" ry=\"35.4\" fill=\"url(#p13-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"85\" ry=\"25.5\" fill=\"url(#p13-v)\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "米黄", "price_cents": 9800, "sold_out": false},
        {"glaze": "灰青", "price_cents": 9800, "sold_out": false}
      ]
    },
    {
      "product_id": "P14",
      "name": "点心盘",
      "category": "盘",
      "image": "P14.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p14-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p14-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p14-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p14-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p14-b\" d=\"M72,200C72.3,200.9 71.1,203.7 74,205.5C76.9,207.3 87,210.1 89.6,211A70.4,21.1 0 0 0 230.4,211C233,210.1 243.1,207.3 246,205.5C248.9,203.7 247.7,200.9 248,200A88,26.4 0 0 0 72,200Z\"/><clipPath id=\"p14-c\"><use href=\"#p14-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p14-bg)\"/><ellipse cx=\"160\" cy=\"218.1\" rx=\"79.2\" ry=\"28.5\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p14-b\" fill=\"url(#p14-g)\"/><use href=\"#p14-b\" fill=\"url(#p14-v)\"/><g clip-path=\"url(#p14-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"88\" ry=\"26.4\" fill=\"url(#p14-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"61.6\" ry=\"18.5\" fill=\"url(#p14-v)\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "粉青", "price_cents": 6800, "sold_out": false},
        {"glaze": "柿红", "price_cents": 6800, "sold_out": false}
      ]
    },
    {
      "product_id": "P15",
      "name": "鱼盘",
      "category": "盘",
      "image": "P15.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p15-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p15-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p15-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p15-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p15-b\" d=\"M20,200C20.3,201 17.3,204 22,206C26.7,208 43.7,211 48,212A112,21.3 0 0 0 272,212C276.3,211 293.3,208 298,206C302.7,204 299.7,201 300,200A140,26.6 0 0 0 20,200Z\"/><clipPath id=\"p15-c\"><use href=\"#p15-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p15-bg)\"/><ellipse cx=\"160\" cy=\"219.2\" rx=\"126\" ry=\"28.7\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p15-b\" fill=\"url(#p15-g)\"/><use href=\"#p15-b\" fill=\"url(#p15-v)\"/><g clip-path=\"url(#p15-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"140\" ry=\"26.6\" fill=\"url(#p15-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"106.4\" ry=\"20.2\" fill=\"url(#p15-v)\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "乌金", "price_cents": 25800, "sold_out": false},
        {"glaze": "铁锈", "price_cents": 0, "sold_out": true}
      ]
    },
    {
      "product_id": "P16",
      "name": "深盘",
      "category": "盘",
      "image": "P16.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p16-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p16-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p16-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p16-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p16-b\" d=\"M42,200C42.3,202.5 40.1,210 44,215C47.9,220 62,227.5 65.6,230A94.4,28.3 0 0 0 254.4,230C258,227.5 272.1,220 276,215C279.9,210 277.7,202.5 278,200A118,35.4 0 0 0 42,200Z\"/><clipPath id=\"p16-c\"><use href=\"#p16-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p16-bg)\"/><ellipse cx=\"160\" cy=\"239.6\" rx=\"106.2\" ry=\"38.2\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p16-b\" fill=\"url(#p16-g)\"/><use href=\"#p16-b\" fill=\"url(#p16-v)\"/><g clip-path=\"url(#p16-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"118\" ry=\"35.4\" fill=\"url(#p16-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"82.6\" ry=\"24.8\" fill=\"url(#p16-v)\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "窑变", "price_cents": 14800, "sold_out": false},
        {"glaze": "天青", "price_cents": 14800, "sold_out": false}
      ]
    },
    {
      "product_id": "P17",
      "name": "茶托",
      "category": "盘",
      "image": "P17.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p17-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p17-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p17-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p17-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p17-b\" d=\"M82,200C82.3,200.8 81.4,203.3 84,205C86.6,206.7 95.3,209.2 97.6,210A62.4,17.5 0 0 0 222.4,210C224.7,209.2 233.4,206.7 236,205C238.6,203.3 237.7,200.8 238,200A78,21.8 0 0 0 82,200Z\"/><clipPath id=\"p17-c\"><use href=\"#p17-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p17-bg)\"/><ellipse cx=\"160\" cy=\"215.9\" rx=\"70.2\" ry=\"23.6\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p17-b\" fill=\"url(#p17-g)\"/><use href=\"#p17-b\" fill=\"url(#p17-v)\"/><g clip-path=\"url(#p17-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"78\" ry=\"21.8\" fill=\"url(#p17-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"31.2\" ry=\"8.7\" fill=\"none\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "<g fill=\"%SHADE%\" fill-opacity=\"0.6\"><circle cx=\"174.9\" cy=\"172.3\" r=\"2.2\"/><circle cx=\"261.2\" cy=\"249.8\" r=\"1.7\"/><circle cx=\"85.9\" cy=\"246.9\" r=\"1\"/><circle cx=\"205.8\" cy=\"172.8\" r=\"2.3\"/><circle cx=\"204.2\" cy=\"146.1\" r=\"2.2\"/><circle cx=\"219.4\" cy=\"179.5\" r=\"1.1\"/><circle cx=\"112.6\" cy=\"185.3\" r=\"2\"/><circle cx=\"80\" cy=\"180.4\" r=\"2.1\"/><circle cx=\"201\" cy=\"127.6\" r=\"1\"/><circle cx=\"237\" cy=\"140.1\" r=\"1.1\"/><circle cx=\"193.4\" cy=\"198.4\" r=\"1\"/><circle cx=\"218.1\" cy=\"174.2\" r=\"2.3\"/><circle cx=\"208.5\" cy=\"242.2\" r=\"1.2\"/><circle cx=\"244.2\" cy=\"155.7\" r=\"1.3\"/><circle cx=\"82.2\" cy=\"113.2\" r=\"2\"/><circle cx=\"235.9\" cy=\"162.2\" r=\"1.3\"/><circle cx=\"71\" cy=\"226.8\" r=\"2.2\"/><circle cx=\"136.2\" cy=\"212.9\" r=\"1.9\"/><circle cx=\"101.8\" cy=\"201.9\" r=\"1.6\"/><circle cx=\"229.8\" cy=\"239.9\" r=\"2.3\"/><circle cx=\"94.4\" cy=\"184.7\" r=\"1.6\"/><circle cx=\"122.9\" cy=\"115.2\" r=\"1.3\"/><circle cx=\"81.4\" cy=\"203.8\" r=\"1\"/><circle cx=\"259.7\" cy=\"119.9\" r=\"1.7\"/><circle cx=\"246.2\" cy=\"119.2\" r=\"1\"/><circle cx=\"159.5\" cy=\"200.2\" r=\"2.1\"/><circle cx=\"190.8\" cy=\"196.6\" r=\"1\"/><circle cx=\"155.2\" cy=\"235.4\" r=\"2.3\"/><circle cx=\"139.8\" cy=\"177.4\" r=\"1.8\"/><circle cx=\"127.6\" cy=\"230.7\" r=\"1.5\"/><circle cx=\"162.8\" cy=\"99.7\" r=\"1.6\"/><circle cx=\"256.9\" cy=\"116.1\" r=\"1.3\"/><circle cx=\"222.6\" cy=\"219\" r=\"1.2\"/><circle cx=\"231.6\" cy=\"237.1\" r=\"1.9\"/><circle cx=\"171.3\" cy=\"175\" r=\"1.4\"/><circle cx=\"142.1\" cy=\"99.5\" r=\"1.7\"/></g>",
      "variants": [
        {"glaze": "芝麻釉", "price_cents": 3800, "sold_out": false},
        {"glaze": "茶叶末", "price_cents": 3800, "sold_out": false}
      ]
    },
    {
      "product_id": "P18",
      "name": "寿司长盘",
      "category": "盘",
      "image": "P18.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p18-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p18-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p18-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p18-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p18-b\" d=\"M18,200C18.3,200.9 15.3,203.7 20,205.5C24.7,207.3 42,210.1 46.4,211A113.6,17 0 0 0 273.6,211C278,210.1 295.3,207.3 300,205.5C304.7,203.7 301.7,200.9 302,200A142,21.3 0 0 0 18,200Z\"/><clipPath id=\"p18-c\"><use href=\"#p18-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p18-bg)\"/><ellipse cx=\"160\" cy=\"216.8\" rx=\"127.8\" ry=\"23\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p18-b\" fill=\"url(#p18-g)\"/><use href=\"#p18-b\" fill=\"url(#p18-v)\"/><g clip-path=\"url(#p18-c)\">%SPECKLE%</g><ellipse cx=\"160\" cy=\"200\" rx=\"142\" ry=\"21.3\" fill=\"url(#p18-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"202\" rx=\"113.6\" ry=\"17\" fill=\"url(#p18-v)\" stroke=\"%SHADE%\" stroke-opacity=\"0.55\" stroke-width=\"1.5\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "霁红", "price_cents": 16800, "sold_out": false},
        {"glaze": "月白", "price_cents": 16800, "sold_out": false}
      ]
    },
    {
      "product_id": "P19",
      "name": "茶壶",
      "category": "壶",
      "image": "P19.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p19-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p19-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p19-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p19-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p19-b\" d=\"M110,150C105.7,153 90,159 84,168C78,177 73.3,192.7 74,204C74.7,215.3 81.7,228.3 88,236C94.3,243.7 106.7,247 112,250C117.3,253 118.7,253.3 120,254A40,6.4 0 0 0 200,254C201.3,253.3 202.7,253 208,250C213.3,247 225.7,243.7 232,236C238.3,228.3 245.3,215.3 246,204C246.7,192.7 242,177 236,168C230,159 214.3,153 210,150A50,8 0 0 0 110,150Z\"/><clipPath id=\"p19-c\"><use href=\"#p19-b\"/></clipPath><path id=\"p19-lid-b\" d=\"M140,134C136.7,135 124.3,137.3 120,140C115.7,142.7 115,148.3 114,150A46,7.4 0 0 0 206,150C205,148.3 204.3,142.7 200,140C195.7,137.3 183.3,135 180,134A20,3.2 0 0 0 140,134Z\"/><clipPath id=\"p19-lid-c\"><use href=\"#p19-lid-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p19-bg)\"/><ellipse cx=\"160\" cy=\"256.2\" rx=\"77.4\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M84,196C48,192 50,158 34,146\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"15\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M84,196C48,192 50,158 34,146\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"7.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M230,176C284,172 284,236 226,234\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"13\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M230,176C284,172 284,236 226,234\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"6.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p19-b\" fill=\"url(#p19-g)\"/><use href=\"#p19-b\" fill=\"url(#p19-v)\"/><g clip-path=\"url(#p19-c)\">%SPECKLE%<path d=\"M114.1,166.6C113.6,168.5 112,173.9 111.2,177.6C110.4,181.2 110,184.8 109.4,188.5C108.7,192.1 107.6,195.8 107.5,199.4C107.3,203 108.2,208.5 108.4,210.3\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M120,247L120,254A40,6.4 0 0 0 200,254L200,247A40,6.4 0 0 1 120,247Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"150\" rx=\"50\" ry=\"8\" fill=\"url(#p19-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><use href=\"#p19-lid-b\" fill=\"url(#p19-g)\"/><use href=\"#p19-lid-b\" fill=\"url(#p19-v)\"/><g clip-path=\"url(#p19-lid-c)\"></g><ellipse cx=\"160\" cy=\"134\" rx=\"20\" ry=\"3.2\" fill=\"url(#p19-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><circle cx=\"160\" cy=\"129\" r=\"8\" fill=\"%SHADE%\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "铁锈", "price_cents": 39800, "sold_out": false},
        {"glaze": "天青", "price_cents": 39800, "sold_out": false}
      ]
    },
    {
      "product_id": "P20",
      "name": "咖啡手冲壶",
      "category": "壶",
      "image": "P20.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p20-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p20-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p20-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p20-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p20-b\" d=\"M122,152C120,155 113.7,159.7 110,170C106.3,180.3 101,201.3 100,214C99,226.7 102.3,239.3 104,246C105.7,252.7 109,252.7 110,254A50,8 0 0 0 210,254C211,252.7 214.3,252.7 216,246C217.7,239.3 221,226.7 220,214C219,201.3 213.7,180.3 210,170C206.3,159.7 200,155 198,152A38,6.1 0 0 0 122,152Z\"/><clipPath id=\"p20-c\"><use href=\"#p20-b\"/></clipPath><path id=\"p20-lid-b\" d=\"M146,141C143.3,141.5 133.3,142.2 130,144C126.7,145.8 126.7,150.7 126,152A34,5.4 0 0 0 194,152C193.3,150.7 193.3,145.8 190,144C186.7,142.2 176.7,141.5 174,141A14,2.2 0 0 0 146,141Z\"/><clipPath id=\"p20-lid-c\"><use href=\"#p20-lid-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p20-bg)\"/><ellipse cx=\"160\" cy=\"256.7\" rx=\"56\" ry=\"10.8\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M110,226C68,226 82,142 44,128\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"10\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M110,226C68,226 82,142 44,128\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M212,168C266,160 268,238 214,240\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"12\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M212,168C266,160 268,238 214,240\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p20-b\" fill=\"url(#p20-g)\"/><use href=\"#p20-b\" fill=\"url(#p20-v)\"/><g clip-path=\"url(#p20-c)\">%SPECKLE%<path d=\"M129.7,168.3C129.4,170.1 128.3,175.5 127.7,179C127.1,182.6 126.7,186.2 126.2,189.7C125.7,193.3 125.2,196.9 124.7,200.4C124.2,204 123.5,209.4 123.2,211.2\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"152\" rx=\"38\" ry=\"6.1\" fill=\"url(#p20-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><use href=\"#p20-lid-b\" fill=\"url(#p20-g)\"/><use href=\"#p20-lid-b\" fill=\"url(#p20-v)\"/><g clip-path=\"url(#p20-lid-c)\"></g><ellipse cx=\"160\" cy=\"141\" rx=\"14\" ry=\"2.2\" fill=\"url(#p20-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><circle cx=\"160\" cy=\"136\" r=\"7\" fill=\"%SHADE%\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "乌金", "price_cents": 32800, "sold_out": false},
        {"glaze": "灰青", "price_cents": 32800, "sold_out": false}
      ]
    },
    {
      "product_id": "P21",
      "name": "酒壶",
      "category": "壶",
      "image": "P21.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p21-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p21-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p21-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p21-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p21-b\" d=\"M138,92C138.5,96.7 141.7,111.7 141,120C140.3,128.3 139.2,132.7 134,142C128.8,151.3 115.3,164 110,176C104.7,188 101.7,202.3 102,214C102.3,225.7 108.3,239.3 112,246C115.7,252.7 122,252.7 124,254A36,5.8 0 0 0 196,254C198,252.7 204.3,252.7 208,246C211.7,239.3 217.7,225.7 218,214C218.3,202.3 215.3,188 210,176C204.7,164 191.2,151.3 186,142C180.8,132.7 179.7,128.3 179,120C178.3,111.7 181.5,96.7 182,92A22,3.5 0 0 0 138,92Z\"/><clipPath id=\"p21-c\"><use href=\"#p21-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p21-bg)\"/><ellipse cx=\"160\" cy=\"256.2\" rx=\"52.2\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M190,148C266,144 266,210 214,210\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"9\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M190,148C266,144 266,210 214,210\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"4.5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p21-b\" fill=\"url(#p21-g)\"/><use href=\"#p21-b\" fill=\"url(#p21-v)\"/><g clip-path=\"url(#p21-c)\">%SPECKLE%<path d=\"M148.1,117.9C147.6,120.8 146.7,129.3 145.3,134.9C143.8,140.6 141.7,146.3 139.5,151.9C137.3,157.6 134.1,163.3 132.1,168.9C130.1,174.6 128.4,183.1 127.7,186\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><path d=\"M124,247L124,254A36,5.8 0 0 0 196,254L196,247A36,5.8 0 0 1 124,247Z\" fill=\"#C9A57E\"/><ellipse cx=\"160\" cy=\"92\" rx=\"22\" ry=\"3.5\" fill=\"url(#p21-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><path d=\"M140,93L126,86L144,101Z\" fill=\"%SHADE%\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "窑变", "price_cents": 28800, "sold_out": false},
        {"glaze": "柿红", "price_cents": 28800, "sold_out": false}
      ]
    },
    {
      "product_id": "P22",
      "name": "酱油壶",
      "category": "壶",
      "image": "P22.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p22-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p22-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p22-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p22-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p22-b\" d=\"M128,128C127.7,133 128.3,147 126,158C123.7,169 115.7,182 114,194C112.3,206 114,221.7 116,230C118,238.3 124.3,241.7 126,244A34,5.4 0 0 0 194,244C195.7,241.7 202,238.3 204,230C206,221.7 207.7,206 206,194C204.3,182 196.3,169 194,158C191.7,147 192.3,133 192,128A32,5.1 0 0 0 128,128Z\"/><clipPath id=\"p22-c\"><use href=\"#p22-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p22-bg)\"/><ellipse cx=\"160\" cy=\"246.2\" rx=\"41.4\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><path d=\"M194,150C234,148 234,208 204,210\" fill=\"none\" stroke=\"%SHADE%\" stroke-width=\"10\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M194,150C234,148 234,208 204,210\" fill=\"none\" stroke=\"%BODY%\" stroke-width=\"5\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><use href=\"#p22-b\" fill=\"url(#p22-g)\"/><use href=\"#p22-b\" fill=\"url(#p22-v)\"/><g clip-path=\"url(#p22-c)\">%SPECKLE%<path d=\"M139.4,146.6C139.3,148.6 139.3,154.7 138.8,158.7C138.2,162.8 137.1,166.9 136.2,170.9C135.4,175 134.5,179 133.7,183.1C132.9,187.2 131.9,193.2 131.5,195.3\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"128\" rx=\"32\" ry=\"5.1\" fill=\"url(#p22-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><path d=\"M130,130L114,122L134,142Z\" fill=\"%SHADE%\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "霁红", "price_cents": 19800, "sold_out": false},
        {"glaze": "粉青", "price_cents": 0, "sold_out": true}
      ]
    },
    {
      "product_id": "P23",
      "name": "花器",
      "category": "壶",
      "image": "P23.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p23-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p23-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p23-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p23-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p23-b\" d=\"M130,92C131.2,96.7 136.3,110.3 137,120C137.7,129.7 138.8,139 134,150C129.2,161 114.3,174.3 108,186C101.7,197.7 96.7,209.7 96,220C95.3,230.3 100,242 104,248C108,254 117.3,254.7 120,256A40,6.4 0 0 0 200,256C202.7,254.7 212,254 216,248C220,242 224.7,230.3 224,220C223.3,209.7 218.3,197.7 212,186C205.7,174.3 190.8,161 186,150C181.2,139 182.3,129.7 183,120C183.7,110.3 188.8,96.7 190,92A30,4.8 0 0 0 130,92Z\"/><clipPath id=\"p23-c\"><use href=\"#p23-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p23-bg)\"/><ellipse cx=\"160\" cy=\"258.2\" rx=\"57.6\" ry=\"9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p23-b\" fill=\"url(#p23-g)\"/><use href=\"#p23-b\" fill=\"url(#p23-v)\"/><g clip-path=\"url(#p23-c)\">%SPECKLE%<path d=\"M145.5,118.2C145.4,121.1 145.2,129.7 144.8,135.5C144.3,141.2 144.3,146.9 142.7,152.7C141,158.4 137.5,164.2 135,169.9C132.4,175.6 128.8,184.2 127.5,187.1\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"92\" rx=\"30\" ry=\"4.8\" fill=\"url(#p23-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/></svg>\n",
      "speckle": "",
      "variants": [
        {"glaze": "月白", "price_cents": 23800, "sold_out": false},
        {"glaze": "茶叶末", "price_cents": 23800, "sold_out": false}
      ]
    },
    {
      "product_id": "P24",
      "name": "茶叶罐",
      "category": "壶",
      "image": "P24.svg",
      "image_tpl": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 320\" width=\"320\" height=\"320\"><defs><radialGradient id=\"p24-bg\" cx=\"0.5\" cy=\"0.4\" r=\"0.75\"><stop offset=\"0\" stop-color=\"#FDFBF7\"/><stop offset=\"1\" stop-color=\"#EFE6D8\"/></radialGradient><linearGradient id=\"p24-g\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"0.28\" stop-color=\"%LIGHT%\"/><stop offset=\"0.66\" stop-color=\"%BODY%\"/><stop offset=\"1\" stop-color=\"%SHADE%\"/></linearGradient><linearGradient id=\"p24-v\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%LIGHT%\" stop-opacity=\"0.35\"/><stop offset=\"0.45\" stop-color=\"%BODY%\" stop-opacity=\"0\"/><stop offset=\"1\" stop-color=\"#1F1712\" stop-opacity=\"0.28\"/></linearGradient><linearGradient id=\"p24-in\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"%SHADE%\"/><stop offset=\"1\" stop-color=\"%BODY%\"/></linearGradient><path id=\"p24-b\" d=\"M108,140C107.7,150 106,182.7 106,200C106,217.3 106.7,235 108,244C109.3,253 113,252.3 114,254A46,7.4 0 0 0 206,254C207,252.3 210.7,253 212,244C213.3,235 214,217.3 214,200C214,182.7 212.3,150 212,140A52,8.3 0 0 0 108,140Z\"/><clipPath id=\"p24-c\"><use href=\"#p24-b\"/></clipPath><path id=\"p24-lid-b\" d=\"M104,112C104,115.3 103.3,127.3 104,132C104.7,136.7 107.3,138.7 108,140A52,8.3 0 0 0 212,140C212.7,138.7 215.3,136.7 216,132C216.7,127.3 216,115.3 216,112A56,9 0 0 0 104,112Z\"/><clipPath id=\"p24-lid-c\"><use href=\"#p24-lid-b\"/></clipPath></defs><rect width=\"320\" height=\"320\" fill=\"url(#p24-bg)\"/><ellipse cx=\"160\" cy=\"256.5\" rx=\"51.5\" ry=\"9.9\" fill=\"#3A2E24\" fill-opacity=\"0.15\"/><use href=\"#p24-b\" fill=\"url(#p24-g)\"/><use href=\"#p24-b\" fill=\"url(#p24-v)\"/><g clip-path=\"url(#p24-c)\">%SPECKLE%<path d=\"M127.4,158.2C127.3,160.2 127.2,166.2 127.1,170.2C127.1,174.2 127,178.2 126.9,182.2C126.8,186.2 126.7,190.2 126.6,194.2C126.6,198.1 126.7,204.1 126.7,206.1\" fill=\"none\" stroke=\"#FFFFFF\" stroke-opacity=\"0.4\" stroke-width=\"5\" stroke-linecap=\"round\"/></g><ellipse cx=\"160\" cy=\"140\" rx=\"52\" ry=\"8.3\" fill=\"url(#p24-in)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><use href=\"#p24-lid-b\" fill=\"url(#p24-g)\"/><use href=\"#p24-lid-b\" fill=\"url(#p24-v)\"/><g clip-path=\"url(#p24-lid-c)\"></g><ellipse cx=\"160\" cy=\"112\" rx=\"56\" ry=\"9\" fill=\"url(#p24-g)\" stroke=\"%LIGHT%\" stroke-width=\"2\"/><ellipse cx=\"160\" cy=\"108\" rx=\"11\" ry=\"5\" fill=\"%SHADE%\"/></svg>\n",
      "speckle": "<g fill=\"%SHADE%\" fill-opacity=\"0.6\"><circle cx=\"174.9\" cy=\"172.3\" r=\"2.2\"/><circle cx=\"261.2\" cy=\"249.8\" r=\"1.7\"/><circle cx=\"85.9\" cy=\"246.9\" r=\"1\"/><circle cx=\"205.8\" cy=\"172.8\" r=\"2.3\"/><circle cx=\"204.2\" cy=\"146.1\" r=\"2.2\"/><circle cx=\"219.4\" cy=\"179.5\" r=\"1.1\"/><circle cx=\"112.6\" cy=\"185.3\" r=\"2\"/><circle cx=\"80\" cy=\"180.4\" r=\"2.1\"/><circle cx=\"201\" cy=\"127.6\" r=\"1\"/><circle cx=\"237\" cy=\"140.1\" r=\"1.1\"/><circle cx=\"193.4\" cy=\"198.4\" r=\"1\"/><circle cx=\"218.1\" cy=\"174.2\" r=\"2.3\"/><circle cx=\"208.5\" cy=\"242.2\" r=\"1.2\"/><circle cx=\"244.2\" cy=\"155.7\" r=\"1.3\"/><circle cx=\"82.2\" cy=\"113.2\" r=\"2\"/><circle cx=\"235.9\" cy=\"162.2\" r=\"1.3\"/><circle cx=\"71\" cy=\"226.8\" r=\"2.2\"/><circle cx=\"136.2\" cy=\"212.9\" r=\"1.9\"/><circle cx=\"101.8\" cy=\"201.9\" r=\"1.6\"/><circle cx=\"229.8\" cy=\"239.9\" r=\"2.3\"/><circle cx=\"94.4\" cy=\"184.7\" r=\"1.6\"/><circle cx=\"122.9\" cy=\"115.2\" r=\"1.3\"/><circle cx=\"81.4\" cy=\"203.8\" r=\"1\"/><circle cx=\"259.7\" cy=\"119.9\" r=\"1.7\"/><circle cx=\"246.2\" cy=\"119.2\" r=\"1\"/><circle cx=\"159.5\" cy=\"200.2\" r=\"2.1\"/><circle cx=\"190.8\" cy=\"196.6\" r=\"1\"/><circle cx=\"155.2\" cy=\"235.4\" r=\"2.3\"/><circle cx=\"139.8\" cy=\"177.4\" r=\"1.8\"/><circle cx=\"127.6\" cy=\"230.7\" r=\"1.5\"/><circle cx=\"162.8\" cy=\"99.7\" r=\"1.6\"/><circle cx=\"256.9\" cy=\"116.1\" r=\"1.3\"/><circle cx=\"222.6\" cy=\"219\" r=\"1.2\"/><circle cx=\"231.6\" cy=\"237.1\" r=\"1.9\"/><circle cx=\"171.3\" cy=\"175\" r=\"1.4\"/><circle cx=\"142.1\" cy=\"99.5\" r=\"1.7\"/></g>",
      "variants": [
        {"glaze": "芝麻釉", "price_cents": 26800, "sold_out": false},
        {"glaze": "米黄", "price_cents": 26800, "sold_out": false}
      ]
    }
  ];

  var VARIANTS = [
    {"product_id": "P01", "name": "手捏马克杯", "category": "杯", "glaze": "天青", "price_cents": 12800},
    {"product_id": "P01", "name": "手捏马克杯", "category": "杯", "glaze": "月白", "price_cents": 12800},
    {"product_id": "P02", "name": "拉坯茶杯", "category": "杯", "glaze": "粉青", "price_cents": 9800},
    {"product_id": "P02", "name": "拉坯茶杯", "category": "杯", "glaze": "芝麻釉", "price_cents": 9800},
    {"product_id": "P03", "name": "高足品茗杯", "category": "杯", "glaze": "乌金", "price_cents": 8800},
    {"product_id": "P03", "name": "高足品茗杯", "category": "杯", "glaze": "窑变", "price_cents": 9800},
    {"product_id": "P04", "name": "咖啡拿铁杯", "category": "杯", "glaze": "霁红", "price_cents": 13800},
    {"product_id": "P04", "name": "咖啡拿铁杯", "category": "杯", "glaze": "米黄", "price_cents": 0},
    {"product_id": "P05", "name": "直筒水杯", "category": "杯", "glaze": "茶叶末", "price_cents": 7800},
    {"product_id": "P05", "name": "直筒水杯", "category": "杯", "glaze": "天青", "price_cents": 7800},
    {"product_id": "P06", "name": "敞口茶盏", "category": "杯", "glaze": "铁锈", "price_cents": 6800},
    {"product_id": "P06", "name": "敞口茶盏", "category": "杯", "glaze": "灰青", "price_cents": 6800},
    {"product_id": "P07", "name": "饭碗", "category": "碗", "glaze": "月白", "price_cents": 8800},
    {"product_id": "P07", "name": "饭碗", "category": "碗", "glaze": "粉青", "price_cents": 8800},
    {"product_id": "P08", "name": "汤碗", "category": "碗", "glaze": "米黄", "price_cents": 12800},
    {"product_id": "P08", "name": "汤碗", "category": "碗", "glaze": "窑变", "price_cents": 13800},
    {"product_id": "P09", "name": "面碗", "category": "碗", "glaze": "灰青", "price_cents": 15800},
    {"product_id": "P09", "name": "面碗", "category": "碗", "glaze": "柿红", "price_cents": 0},
    {"product_id": "P10", "name": "斗笠碗", "category": "碗", "glaze": "天青", "price_cents": 11800},
    {"product_id": "P10", "name": "斗笠碗", "category": "碗", "glaze": "乌金", "price_cents": 11800},
    {"product_id": "P11", "name": "粥碗", "category": "碗", "glaze": "芝麻釉", "price_cents": 7800},
    {"product_id": "P11", "name": "粥碗", "category": "碗", "glaze": "月白", "price_cents": 7800},
    {"product_id": "P12", "name": "沙拉大碗", "category": "碗", "glaze": "茶叶末", "price_cents": 19800},
    {"product_id": "P12", "name": "沙拉大碗", "category": "碗", "glaze": "霁红", "price_cents": 20800},
    {"product_id": "P13", "name": "餐盘", "category": "盘", "glaze": "米黄", "price_cents": 9800},
    {"product_id": "P13", "name": "餐盘", "category": "盘", "glaze": "灰青", "price_cents": 9800},
    {"product_id": "P14", "name": "点心盘", "category": "盘", "glaze": "粉青", "price_cents": 6800},
    {"product_id": "P14", "name": "点心盘", "category": "盘", "glaze": "柿红", "price_cents": 6800},
    {"product_id": "P15", "name": "鱼盘", "category": "盘", "glaze": "乌金", "price_cents": 25800},
    {"product_id": "P15", "name": "鱼盘", "category": "盘", "glaze": "铁锈", "price_cents": 0},
    {"product_id": "P16", "name": "深盘", "category": "盘", "glaze": "窑变", "price_cents": 14800},
    {"product_id": "P16", "name": "深盘", "category": "盘", "glaze": "天青", "price_cents": 14800},
    {"product_id": "P17", "name": "茶托", "category": "盘", "glaze": "芝麻釉", "price_cents": 3800},
    {"product_id": "P17", "name": "茶托", "category": "盘", "glaze": "茶叶末", "price_cents": 3800},
    {"product_id": "P18", "name": "寿司长盘", "category": "盘", "glaze": "霁红", "price_cents": 16800},
    {"product_id": "P18", "name": "寿司长盘", "category": "盘", "glaze": "月白", "price_cents": 16800},
    {"product_id": "P19", "name": "茶壶", "category": "壶", "glaze": "铁锈", "price_cents": 39800},
    {"product_id": "P19", "name": "茶壶", "category": "壶", "glaze": "天青", "price_cents": 39800},
    {"product_id": "P20", "name": "咖啡手冲壶", "category": "壶", "glaze": "乌金", "price_cents": 32800},
    {"product_id": "P20", "name": "咖啡手冲壶", "category": "壶", "glaze": "灰青", "price_cents": 32800},
    {"product_id": "P21", "name": "酒壶", "category": "壶", "glaze": "窑变", "price_cents": 28800},
    {"product_id": "P21", "name": "酒壶", "category": "壶", "glaze": "柿红", "price_cents": 28800},
    {"product_id": "P22", "name": "酱油壶", "category": "壶", "glaze": "霁红", "price_cents": 19800},
    {"product_id": "P22", "name": "酱油壶", "category": "壶", "glaze": "粉青", "price_cents": 0},
    {"product_id": "P23", "name": "花器", "category": "壶", "glaze": "月白", "price_cents": 23800},
    {"product_id": "P23", "name": "花器", "category": "壶", "glaze": "茶叶末", "price_cents": 23800},
    {"product_id": "P24", "name": "茶叶罐", "category": "壶", "glaze": "芝麻釉", "price_cents": 26800},
    {"product_id": "P24", "name": "茶叶罐", "category": "壶", "glaze": "米黄", "price_cents": 26800}
  ];

  /* 用模板 + 釉色生成图片的 data URI（与 02-inputs/images/ 下的主图逐字节一致）。 */
  function svgFor(product, glaze) {
    var g = GLAZES[glaze] || { "body": "#999999", "shade": "#666666", "light": "#CCCCCC", "speckle": false };
    var svg = product.image_tpl.split("%SPECKLE%").join(g.speckle ? product.speckle : "")
      .split("%BODY%").join(g.body)
      .split("%SHADE%").join(g.shade)
      .split("%LIGHT%").join(g.light);
    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  }

  global.CATALOG = {
    brand: "釉岸手作陶瓷",
    categories: ["杯", "碗", "盘", "壶"],
    glazes: GLAZES,
    products: PRODUCTS,
    variants: VARIANTS,
    svgFor: svgFor
  };
})(window);
