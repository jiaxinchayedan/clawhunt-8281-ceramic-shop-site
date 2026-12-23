/* 购物车状态：localStorage 持久化、整数分金额、顶部角标。四页共用。 */
(function (global) {
  "use strict";

  var STORAGE_KEY = "youan-cart-v1";
  var ORDER_SEQ_KEY = "youan-order-seq";
  var MAX_QTY = 99;

  function catalog() {
    return global.CATALOG || { products: [], variants: [] };
  }

  function findProduct(productId) {
    var list = catalog().products;
    for (var i = 0; i < list.length; i++) {
      if (list[i].product_id === productId) return list[i];
    }
    return null;
  }

  function findVariant(productId, glaze) {
    var list = catalog().variants;
    for (var i = 0; i < list.length; i++) {
      if (list[i].product_id === productId && list[i].glaze === glaze) return list[i];
    }
    return null;
  }

  /* 约定：catalog.csv 里 price_cents 为 0 的规格行是已售罄规格。 */
  function isSoldOut(variant) {
    return !variant || variant.price_cents === 0;
  }

  function find(items, productId, glaze) {
    for (var i = 0; i < items.length; i++) {
      if (items[i].product_id === productId && items[i].glaze === glaze) return items[i];
    }
    return null;
  }

  function readStorage() {
    try {
      var raw = global.localStorage.getItem(STORAGE_KEY);
      var data = raw ? JSON.parse(raw) : [];
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  /* 只保留目录里存在且在售的规格，数量取 1–99 的整数，重复行合并。 */
  function normalize(list) {
    var out = [];
    list.forEach(function (entry) {
      if (!entry || typeof entry !== "object") return;
      var variant = findVariant(entry.product_id, entry.glaze);
      if (isSoldOut(variant)) return;
      var qty = Math.floor(Number(entry.qty));
      if (!isFinite(qty) || qty < 1) return;
      qty = Math.min(qty, MAX_QTY);
      var hit = find(out, variant.product_id, variant.glaze);
      if (hit) hit.qty = Math.min(hit.qty + qty, MAX_QTY);
      else out.push({ product_id: variant.product_id, glaze: variant.glaze, qty: qty });
    });
    return out;
  }

  function load() {
    return normalize(readStorage());
  }

  function save(items) {
    try {
      global.localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
    } catch (e) {
      /* 隐私模式等场景下写不进去：本次会话内仍可继续操作 */
    }
  }

  function add(productId, glaze, qty) {
    var items = load();
    var variant = findVariant(productId, glaze);
    if (isSoldOut(variant)) return items;
    var n = Math.floor(Number(qty));
    if (!isFinite(n) || n < 1) n = 1;
    n = Math.min(n, MAX_QTY);
    var hit = find(items, productId, glaze);
    if (hit) hit.qty = Math.min(hit.qty + n, MAX_QTY);
    else items.push({ product_id: productId, glaze: glaze, qty: n });
    save(items);
    return items;
  }

  function setQty(productId, glaze, qty) {
    var items = load();
    var hit = find(items, productId, glaze);
    if (!hit) return items;
    var n = Math.floor(Number(qty));
    if (!isFinite(n) || n < 1) return remove(productId, glaze);
    hit.qty = Math.min(n, MAX_QTY);
    save(items);
    return items;
  }

  function remove(productId, glaze) {
    var items = load().filter(function (item) {
      return !(item.product_id === productId && item.glaze === glaze);
    });
    save(items);
    return items;
  }

  function clear() {
    save([]);
  }

  function count(items) {
    return items.reduce(function (sum, item) { return sum + item.qty; }, 0);
  }

  function lineCents(item) {
    return findVariant(item.product_id, item.glaze).price_cents * item.qty;
  }

  /* 金额一律用整数分相加，只在显示时格式化。 */
  function totalCents(items) {
    return items.reduce(function (sum, item) { return sum + lineCents(item); }, 0);
  }

  function formatYuan(cents) {
    var n = Math.round(cents);
    var yuan = Math.floor(n / 100);
    var fen = n % 100;
    return "¥" + yuan + "." + (fen < 10 ? "0" : "") + fen;
  }

  function renderBadge() {
    var el = document.getElementById("cart-count");
    if (!el) return;
    var n = count(load());
    el.textContent = String(n);
    el.setAttribute("data-count", String(n));
  }

  function pad(value, width) {
    var s = String(value);
    while (s.length < width) s = "0" + s;
    return s;
  }

  function nextOrderNumber() {
    var now = new Date();
    var seq = 1;
    try {
      seq = (parseInt(global.localStorage.getItem(ORDER_SEQ_KEY) || "0", 10) || 0) + 1;
      global.localStorage.setItem(ORDER_SEQ_KEY, String(seq));
    } catch (e) {
      seq = 1;
    }
    return "YA" + now.getFullYear() + pad(now.getMonth() + 1, 2) + pad(now.getDate(), 2) + "-" + pad(seq, 4);
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }

  global.addEventListener("storage", function (event) {
    if (event.key === STORAGE_KEY) renderBadge();
  });

  global.Cart = {
    STORAGE_KEY: STORAGE_KEY,
    MAX_QTY: MAX_QTY,
    findProduct: findProduct,
    findVariant: findVariant,
    isSoldOut: isSoldOut,
    load: load,
    save: save,
    add: add,
    setQty: setQty,
    remove: remove,
    clear: clear,
    count: count,
    lineCents: lineCents,
    totalCents: totalCents,
    formatYuan: formatYuan,
    renderBadge: renderBadge,
    nextOrderNumber: nextOrderNumber,
    escapeHtml: escapeHtml
  };

  renderBadge();
})(window);
