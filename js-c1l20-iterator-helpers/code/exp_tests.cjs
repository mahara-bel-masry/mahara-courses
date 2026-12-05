'use strict';
require('./check.cjs').results().then(function (res) {
  for (const r of res) {
    console.log('test=' + r.n + ' name=' + r.name + ' mode=' + r.mode + ' result=' + (r.pass ? 'pass' : 'fail'));
  }
});
