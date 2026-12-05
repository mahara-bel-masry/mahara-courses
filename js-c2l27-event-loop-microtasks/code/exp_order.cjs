const out = [];
const say = (s) => { out.push(s); console.log(s); };
say('sync start');
setTimeout(() => say('timeout zero'), 0);
Promise.resolve().then(() => say('promise then'));
queueMicrotask(() => say('queueMicrotask'));
say('sync end');
setTimeout(() => console.log('steps: ' + out.length), 10);
