'use strict';
require('./report.cjs').lines().then(function (ls) {
  for (const l of ls) console.log(l);
});
