import { makeClock, drive } from './clock.mjs';
const c = makeClock();
const limit = 2;
let inFlight = 0, maxInFlight = 0, queued = 0, completed = 0;
const queue = [];
function run() {
  inFlight++; maxInFlight = Math.max(maxInFlight, inFlight);
  return new Promise(res => c.set(() => { inFlight--; completed++; res(); if (queue.length) run(queue.shift()); }, 10));
}
const tasks = [];
for (let n = 1; n <= 5; n++) {
  if (inFlight < limit) tasks.push(run());
  else { queued++; tasks.push(new Promise(res => queue.push(() => res(run())))); }
}
await drive(Promise.all(tasks), c);
console.log('max_in_flight', maxInFlight);
console.log('queued', queued);
console.log('completed', completed);
