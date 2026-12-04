'use strict';
// bind بتثبّت كمان أول معاملات: partial application
function price(rate, tax, amount) {
  return amount * rate * (1 + tax);
}
const inEgp = price.bind(null, 50);
const inEgpWithTax = price.bind(null, 50, 0.14);
console.log(inEgp(0.1, 10));
console.log(inEgpWithTax(10));
console.log(inEgpWithTax.length);
console.log(price.length);
