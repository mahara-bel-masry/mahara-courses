'use strict';
// طريقة WeakMap القديمة مقابل #
const priv = new WeakMap();
class Old {
  constructor() { priv.set(this, { n: 1 }); }
  get n() { return priv.get(this).n; }
}
class Neo { #n = 1; get n() { return this.#n; } }
const o = new Old(), n = new Neo();
console.log(o.n, n.n);
console.log(priv.has(o), priv.get(o));
console.log(Object.keys(o), Object.keys(n));
