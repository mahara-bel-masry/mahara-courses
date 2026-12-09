'use strict';
// The "before" version: what the pull request changes.
function total(items, rate) {
  var s = 0;
  for (var i = 0; i < items.length; i++) {
    s = s + items[i].price * items[i].qty;
  }
  s = s + s * rate;
  return s;
}
function names(items) {
  var out = [];
  for (var i = 0; i < items.length; i++) { out.push(items[i].name); }
  return out;
}
module.exports = { total, names };
