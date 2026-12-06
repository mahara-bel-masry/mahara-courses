console.log('sync start');
Promise.resolve('x').then(() => console.log('then ran'));
console.log('sync end');
