Promise.resolve(1)
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => { console.log('step', v); return v + 1; })
  .then((v) => console.log('last', v));
