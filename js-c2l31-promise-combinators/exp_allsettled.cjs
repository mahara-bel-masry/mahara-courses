const hop = (n, v) => (n === 0 ? Promise.resolve(v) : hop(n - 1, v).then((x) => x));
Promise.allSettled([hop(2, 'a'), hop(1, 'b').then(() => { throw new Error('bad'); }), hop(3, 'c')])
  .then((r) => console.log('settled', r.map((x) => x.status).join(' ')));
