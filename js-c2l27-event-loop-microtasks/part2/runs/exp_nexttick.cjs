console.log('sync first');
setTimeout(() => console.log('timeout last'), 0);
Promise.resolve().then(() => console.log('promise after nextTick'));
process.nextTick(() => console.log('nextTick before promise'));
