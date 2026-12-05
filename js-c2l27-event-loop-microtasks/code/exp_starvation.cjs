let count = 0;
const target = 5000;
setTimeout(() => console.log('timer fired after microtasks: ' + count), 0);
function chain() { count += 1; if (count < target) Promise.resolve().then(chain); else console.log('chain finished: ' + count); }
Promise.resolve().then(chain);
