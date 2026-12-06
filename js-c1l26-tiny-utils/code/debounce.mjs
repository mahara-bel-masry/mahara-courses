import { debounce } from '../project/src/index.js';
const calls = [];
const run = debounce((value) => {
  calls.push(value);
  console.log('debounced call with:', value);
}, 20);
run('first');
run('second');
run('third');
console.log('calls before wait:', calls.length);
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('calls after wait:', calls.length);
console.log('value kept:', calls[0]);
let droppedCalls = 0;
const dropped = debounce(() => {
  droppedCalls += 1;
  console.log('this line must not print');
}, 20);
dropped();
dropped.cancel();
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('cancelled calls:', droppedCalls);
const late = debounce((value) => calls.push(value), 20);
late('one');
await new Promise((resolve) => setTimeout(resolve, 60));
late('two');
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('two separate waits:', calls.join(','));
