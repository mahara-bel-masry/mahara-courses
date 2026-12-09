function sumPrice(items) { let s = 0; for (const it of items) s += it.price; return s; }
function averagePrice(items) { if (!items.length) return '0.00'; return (sumPrice(items) / items.length).toFixed(2); }
function firstItem(items) { if (!items.length) return null; return items[0].name; }
function isFree(item) { return item.price === 0; }
function addItem(items, item) { return items.concat([item]); }
function loadConfig(text) { try { const o = JSON.parse(text); return o.timeout; } catch (e) { return null; } }
module.exports = { sumPrice, averagePrice, firstItem, isFree, addItem, loadConfig };
