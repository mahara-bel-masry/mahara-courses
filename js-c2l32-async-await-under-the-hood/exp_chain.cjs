console.log('sync start');
Promise.resolve()
  .then(() => console.log('then one'))
  .then(() => console.log('then two'));
console.log('sync end');
