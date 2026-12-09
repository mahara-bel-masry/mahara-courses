const { formatMoney } = require('./src/money.cjs');
const { totalWithTax } = require('./src/cart.cjs');
const state = { items: [], shown: '' };
let passed = 0;
let failed = 0;
function step(name, ok) {
  if (ok) passed = passed + 1;
  else {
    failed = failed + 1;
    console.log('fail ' + name);
  }
}
state.items.push({ price: 10, qty: 2 });
step('add_item', state.items.length === 1);
const withTax = totalWithTax(state.items, 0.14);
step('total_with_tax', withTax === 22.8);
state.shown = formatMoney(withTax);
step('screen_shows', state.shown === '22.80');
step('screen_has_two_decimals', state.shown.split('.')[1].length === 2);
console.log('steps=' + (passed + failed));
console.log('passed=' + passed);
console.log('failed=' + failed);
