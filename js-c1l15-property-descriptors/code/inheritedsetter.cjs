'use strict';
// setter على الـprototype بيستلم الكتابة، ومفيش خاصية بتتعمل على الكائن
const proto = {
  set mood(v) { this._m = v; },
  get mood() { return this._m || 'none'; },
};
const a = Object.create(proto), b = Object.create(proto);
a.mood = 'happy';
console.log(a.mood, b.mood);
console.log(Object.hasOwn(a, 'mood'), Object.hasOwn(a, '_m'));
console.log(Object.keys(a));
