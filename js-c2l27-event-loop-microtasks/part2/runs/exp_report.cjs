const lines = [
  'queues: two',
  'sync steps in first experiment: two',
  'microtask steps in first experiment: two',
  'timer steps in first experiment: one',
  'nextTick queue: before microtask queue',
  'setImmediate and setTimeout zero: order changes with the phase',
  'starvation chain target: five thousand',
];
lines.forEach((l) => console.log(l));
