const tasks = [1, 2, 3, 4, 5, 6];
const limit = 3;
let running = 0;
let max = 0;
let next = 0;
function pump() {
  while (running < limit && next < tasks.length) {
    const id = tasks[next++];
    running += 1;
    if (running > max) max = running;
    Promise.resolve().then(() => {
      running -= 1;
      pump();
    });
  }
}
pump();
Promise.resolve().then(() => {
  console.log('max concurrent', max);
});
