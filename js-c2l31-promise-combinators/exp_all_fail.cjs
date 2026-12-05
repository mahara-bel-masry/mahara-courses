const hop = (n, v) => (n === 0 ? Promise.resolve(v) : hop(n - 1, v).then((x) => x));
Promise.all([hop(2, 'a'), hop(1, 'x').then(() => { throw new Error('boom'); }), hop(3, 'c')])
  .then(() => console.log('not reached'))
  .catch((e) => console.log('all caught', e.message));
