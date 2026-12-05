const hop = (n, v) => (n === 0 ? Promise.resolve(v) : hop(n - 1, v).then((x) => x));
Promise.race([hop(4, 'slow'), hop(1, 'fast')]).then((v) => console.log('race', v));
