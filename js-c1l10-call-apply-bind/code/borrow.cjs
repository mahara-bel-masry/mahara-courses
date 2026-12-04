'use strict';
// استعارة method من كائن تاني بـcall
const likeArray = { 0: 'a', 1: 'b', 2: 'c', length: 3 };
console.log(Array.isArray(likeArray));
const copy = Array.prototype.slice.call(likeArray);
console.log(copy);
console.log(Array.prototype.map.call('abc', (ch) => ch.toUpperCase()));
console.log(Array.prototype.join.call(likeArray, '-'));
console.log(Object.prototype.toString.call([]));
console.log(Object.prototype.toString.call(null));
