Promise.resolve(2)
  .then((v) => { console.log('first', v); Promise.resolve(v * 10); })
  .then((v) => console.log('second', v));
