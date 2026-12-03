// Pricing helpers for the shop project.
function clampQty(qty) {
  if (qty < 1) return 1;
  if (qty > 20) return 20;
  return qty;
}

function lineTotal(price, qty) {
  return price * clampQty(qty);
}

function subtotal(items) {
  let s = 0;
  for (const it of items) s += lineTotal(it.price, it.qty);
  return s;
}

function discount(s, pct) {
  if (pct <= 0) return s;
  if (pct > 30) pct = 30;
  return s - Math.round((s * pct) / 100);
}

function shipping(s) {
  if (s >= 250) return 0;
  return 25;
}

module.exports = { clampQty, lineTotal, subtotal, discount, shipping };
