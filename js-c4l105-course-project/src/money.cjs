/**
 * @param {number} n
 * @returns {number}
 */
function round2(n) {
  return Math.round(n * 100) / 100;
}

/**
 * @param {number} amount
 * @param {number} rate
 * @returns {number}
 */
function addTax(amount, rate) {
  return round2(amount + amount * rate);
}

/**
 * @param {number} n
 * @returns {string}
 */
function formatMoney(n) {
  return round2(n).toFixed(2);
}

module.exports = { round2, addTax, formatMoney };
