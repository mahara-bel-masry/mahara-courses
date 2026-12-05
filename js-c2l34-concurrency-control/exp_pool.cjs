const tasks = [1, 2, 3, 4, 5];
const limit = 2;
let running = 0;
let next = 0;
function pump() {
  while (running < limit && next < tasks.length) {
    const id = tasks[next++];
    running += 1;
    console.log('task', id, 'start');
    Promise.resolve().then(() => {
      running -= 1;
      console.log('task', id, 'end');
      pump();
    });
  }
}
pump();
