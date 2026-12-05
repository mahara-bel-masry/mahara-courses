'use strict';
require('./check.cjs').table().then(function (rows) {
  for (const r of rows) {
    console.log('op=' + r.op + ' mode=' + r.mode + ' result=' + JSON.stringify(r.result) + ' pulls=' + r.pulls + ' same=' + (r.same ? 'yes' : 'no'));
  }
});
