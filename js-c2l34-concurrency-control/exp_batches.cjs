const total = 50;
const limit = 5;
let running = 0;
let max = 0;
let done = 0;
let batches = 0;
let next = 0;
function pump() {
  while (running < limit && next < total) {
    next += 1;
    running += 1;
    if (running > max) max = running;
    Promise.resolve().then(() => {
      running -= 1;
      done += 1;
      pump();
    });
  }
}
pump();
setTimeout(() => {
  batches = Math.ceil(total / limit);
  console.log('tasks', total);
  console.log('max concurrent', max);
  console.log('batches', batches);
  console.log('done', done);
}, 0);
