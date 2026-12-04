'use strict';
// class expression واسمه الداخلي
const Named = class Inner {
  who() { return Inner.name; }
};
const Anon = class {};
console.log(Named.name, new Named().who());
console.log(typeof Inner);
console.log(Anon.name);
function make(base) { return class extends base { extra() { return 'extra'; } }; }
class Root { root() { return 'root'; } }
const Mixed = make(Root);
const m = new Mixed();
console.log(m.root(), m.extra(), m instanceof Root);
console.log(Mixed.name === '', Object.getPrototypeOf(Mixed) === Root);
