// exp_patch.cjs - patching the crash line hides the bug instead of fixing the input.
const { charge } = require('./proj_web/pay.js');
const input = [{ price: 10, qty: 2 }, undefined];
function guarded(items) {
  let sum = 0;
  for (const it of items) sum += ((it && it.price) || 0) * ((it && it.qty) || 0);
  return sum;
}
let threw = false;
try { charge(input); } catch (e) { threw = e instanceof TypeError; }
const silent = guarded(input);
if (threw && silent === 20) console.log('failing the patch guarded the crash line while the bad item still arrived');
else throw new Error('the guarded patch did not behave as described');
if (silent === 20 && input.length === 2 && input[1] === undefined) console.log('the fix is repairing the input where it is born not the line where it dies');
else throw new Error('the input was not the saved one');
console.log('exit 0');
