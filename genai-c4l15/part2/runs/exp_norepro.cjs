// exp_norepro.cjs - a repair claim means nothing before the original crash is replayed.
const { readLog, headerOf } = require('./trace_lib.cjs');
const { charge } = require('./proj_web/pay.js');
const saved = headerOf(readLog('err_a'));
// the claimed repair: guard the crash line so a missing item is skipped
function patchedCharge(items) {
  let sum = 0;
  for (const it of items) { if (!it) continue; sum += it.price * it.qty; }
  return sum;
}
// the claim is "tested" on a healthy input first: it passes without throwing
const healthy = [{ price: 10, qty: 2 }];
let healthyOk = false;
try { healthyOk = patchedCharge(healthy) === 20; } catch (e) { healthyOk = false; }
if (!healthyOk) throw new Error('the claimed repair did not pass on a healthy input');
// then the original input is replayed: the throw must still carry the saved header
let replayed = '';
try { charge([{ price: 10, qty: 2 }, undefined]); } catch (e) { replayed = e.constructor.name + ': ' + e.message; }
if (replayed !== saved.line) throw new Error('the original crash was not reproduced after the claim');
console.log('failing the repair was claimed before the original crash was replayed');
if (/reading 'price'/.test(replayed)) console.log('the fix is replaying the failing input and matching the saved header first');
else throw new Error('the saved header did not match');
console.log('exit 0');
