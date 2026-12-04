'use strict';
// extends على Array
class Stack extends Array {
  peek() { return this[this.length - 1]; }
}
const s = new Stack();
s.push(1, 2, 3);
console.log(s.length, s.peek(), Array.isArray(s));
console.log(s instanceof Stack, s instanceof Array);
const m = s.map((x) => x * 2);
console.log(m instanceof Stack, m.peek());
console.log(Object.getPrototypeOf(Stack) === Array);
console.log(Object.getPrototypeOf(Stack.prototype) === Array.prototype);
console.log(Stack.from([4, 5]).peek());
