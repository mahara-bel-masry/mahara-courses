const { round2, addTax, formatMoney } = require('./src/money.cjs');
const { total, totalWithTax } = require('./src/cart.cjs');
let passed = 0;
let failed = 0;
function eq(name, got, want) {
  if (got === want) passed = passed + 1;
  else {
    failed = failed + 1;
    console.log('fail ' + name + ' expected=' + want + ' got=' + got);
  }
}
const items = [{ price: 10, qty: 2 }, { price: 5, qty: 3 }];
eq('round2_1', round2(1.2345), 1.23);
eq('round2_zero', round2(0), 0);
eq('add_tax_100', addTax(100, 0.14), 114);
eq('add_tax_zero', addTax(0, 0.14), 0);
eq('format_114', formatMoney(114), '114.00');
eq('total_cart', total(items, 0.14), 35);
eq('total_with_tax', totalWithTax(items, 0.14), 39.9);
eq('format_39_9', formatMoney(39.9), '39.90');
console.log('tests=' + (passed + failed));
console.log('passed=' + passed);
console.log('failed=' + failed);
