const data = require('./data.json');

function total(items) {
  let sum = 0;
  for (const item of items) {
    sum = sum + item.value;
  }
  return sum;
}

function ratio(numerator, divisor) {
  if (divisor === 0) {
    throw new RangeError('divisor is zero');
  }
  return numerator / divisor;
}

function handle(route) {
  if (route === '/sum') {
    return { total: total(data.items), count: data.items.length };
  }
  if (route === '/ratio') {
    return { ratio: ratio(data.numerator, data.divisor) };
  }
  return { ok: true };
}

module.exports = { total: total, ratio: ratio, handle: handle, data: data };
