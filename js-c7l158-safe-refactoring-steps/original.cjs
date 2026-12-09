'use strict';
var rows = [
  { id: 'a1', name: 'Hassan', qty: 2, price: 10 },
  { id: 'b2', name: 'Mona', qty: 1, price: 25 },
  { id: 'c3', name: 'Sami', qty: 4, price: 5 }
];
function total(list) {
  var s = 0;
  for (var i = 0; i < list.length; i++) { s = s + list[i].qty * list[i].price; }
  return s;
}
function label(r) { return r.name + ':' + r.qty; }
module.exports = { rows: rows, total: total, label: label };
