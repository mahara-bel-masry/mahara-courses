import { makeClock, drive } from './clock.mjs';
const c = makeClock();
const pending = new Map();
let sharedCalls = 0;
function call(key) {
  if (!pending.has(key)) { sharedCalls++; pending.set(key, new Promise(r => c.set(() => r('data'), 20))); }
  return pending.get(key);
}
const a = call('x');
const b = call('x');
await drive(Promise.all([a, b]), c);
console.log('shared_calls', sharedCalls);
console.log('callers', 2);
