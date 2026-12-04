'use strict';
// المنشئ ممكن يرجع كائن غير this
class Obj { constructor() { this.a = 1; return { b: 2 }; } }
class Prim { constructor() { this.a = 1; return 5; } }
const o = new Obj(), p = new Prim();
console.log(o, o instanceof Obj);
console.log(p, p instanceof Prim);
const cache = new Map();
class Shared {
  constructor(id) {
    if (cache.has(id)) return cache.get(id);
    this.id = id; cache.set(id, this);
  }
}
console.log(new Shared(1) === new Shared(1), new Shared(1) === new Shared(2));
