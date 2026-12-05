const hop = (n, v) => (n === 0 ? Promise.resolve(v) : hop(n - 1, v).then((x) => x));
Promise.all([hop(3, 'a'), hop(1, 'b'), hop(2, 'c')]).then((r) => console.log('all', r.join(' ')));
