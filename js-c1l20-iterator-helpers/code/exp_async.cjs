'use strict';
const D = require('./data.cjs');
async function main() {
  const st1 = { pulls: 0 };
  const a = await Array.fromAsync(D.asyncSource(st1));
  console.log('fromAsync items=' + a.length + ' sum=' + a.reduce(function (x, y) { return x + y; }, 0) + ' pulls=' + st1.pulls);
  const st2 = { pulls: 0 };
  const b = [];
  for await (const v of D.asyncSource(st2)) { b.push(v); }
  console.log('forAwait items=' + b.length + ' sum=' + b.reduce(function (x, y) { return x + y; }, 0) + ' pulls=' + st2.pulls);
  const st3 = { pulls: 0 };
  const c = [...D.syncSource(st3)];
  console.log('syncSpread items=' + c.length + ' sum=' + c.reduce(function (x, y) { return x + y; }, 0) + ' pulls=' + st3.pulls);
  const st4 = { pulls: 0 };
  const d = D.syncSource(st4).take(2).toArray();
  console.log('helperTake2 items=' + d.length + ' pulls=' + st4.pulls);
}
main();
