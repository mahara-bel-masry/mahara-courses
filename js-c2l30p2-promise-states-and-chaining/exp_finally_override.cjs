Promise.resolve('ok')
  .finally(() => Promise.reject(new Error('cleanup failed')))
  .then((v) => console.log('then ran', v))
  .catch((e) => console.log('caught', e.message));
Promise.resolve('ok')
  .finally(() => console.log('cleanup ran'))
  .then((v) => console.log('value kept', v));
