Promise.resolve('ok')
  .finally(() => console.log('finally one'))
  .then((v) => console.log('value', v));
Promise.reject(new Error('bad'))
  .finally(() => console.log('finally two'))
  .catch((e) => console.log('caught', e.message));
