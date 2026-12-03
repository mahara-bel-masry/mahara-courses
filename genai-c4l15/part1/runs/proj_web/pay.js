// pay.js - totals a paid cart for the shop server.
function charge(items) {
  let sum = 0;
  for (const it of items) sum += it.price * it.qty;
  return sum;
}
module.exports = { charge };
