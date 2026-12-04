'use strict';
// الدالة والكائن الجديد: مين أبوه مين
function Book(title) {
  this.title = title;
}
Book.prototype.describe = function () {
  return 'كتاب: ' + this.title;
};
const first = new Book('الأول');
console.log(first.title);
console.log(first.describe());
console.log(Object.getPrototypeOf(first) === Book.prototype);
console.log(Object.hasOwn(first, 'describe'));
console.log(first.constructor === Book);
console.log(Book.prototype.constructor === Book);
