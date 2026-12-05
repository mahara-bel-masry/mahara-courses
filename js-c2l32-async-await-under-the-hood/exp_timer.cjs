console.log('sync line');
setTimeout(() => console.log('timer line'), 0);
Promise.resolve().then(() => console.log('micro line'));
console.log('sync end');
