const hop = (n, v) => (n === 0 ? Promise.resolve(v) : hop(n - 1, v).then((x) => x));
Promise.any([hop(1, 'no').then(() => { throw new Error('first bad'); }), hop(3, 'yes')])
  .then((v) => console.log('any', v));
