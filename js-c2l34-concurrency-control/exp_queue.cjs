const queue = [];
for (const id of [1, 2, 3, 4]) queue.push(id);
console.log('queued', queue.length);
while (queue.length > 0) {
  queue.shift();
}
console.log('queue empty', queue.length);
