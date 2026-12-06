Promise.reject(new Error('boom'))
  .then(() => console.log('not reached'))
  .catch((e) => console.log('caught', e.message))
  .then(() => console.log('after catch'));
