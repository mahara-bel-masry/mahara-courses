const { addTax } = require('./money.cjs');

/**
 * @param {Array} items
 * @param {number} rate
 * @returns {number}
 */
function total(items, rate) {
  let sum = 0;
  for (const it of items) {
    sum = sum + it.price * it.qty;
  }
  return sum;
}

function totalWithTax(items, rate) {
  return addTax(total(items, rate), rate);
}

module.exports = { total, totalWithTax };
