function sumPrice(items) { let s = 0; for (const it of items) s += it.price; return s; }
function averagePrice(items) { return (sumPrice(items) / items.length).toFixed(1); }
function firstItem(items) { return items[0].name; }
function isFree(item) { return item.price == 0; }
function addItem(items, item) { items.push(item); return items; }
function loadConfig(text) { return JSON.parse(text).timeout; }
module.exports = { sumPrice, averagePrice, firstItem, isFree, addItem, loadConfig };
