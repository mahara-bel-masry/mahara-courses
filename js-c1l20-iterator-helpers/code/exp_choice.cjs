'use strict';
require('./check.cjs').perMode().then(function (per) {
  const ranked = per.slice().sort(function (a, b) { return b.passed - a.passed || (a.mode < b.mode ? -1 : 1); });
  console.log('choice=' + ranked[0].mode + ' passed=' + ranked[0].passed);
  console.log('second=' + ranked[1].mode + ' passed=' + ranked[1].passed);
  console.log('gap=' + (ranked[0].passed - ranked[1].passed));
  console.log('modes=' + per.length);
});
