function risky() {
  throw new Error('sync failure');
}

let thrownOutside = false;
let p;
try {
  p = Promise.try(risky);
} catch (err) {
  thrownOutside = true;
}

console.log('thrown outside:', thrownOutside);
console.log('is promise:', p instanceof Promise);

try {
  await p;
} catch (err) {
  console.log('caught message:', err.message);
}
