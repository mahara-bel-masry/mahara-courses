'use strict';
// الخاص بيغطي الموروث، والحذف بيرجع الموروث
const parent = { color: 'أحمر', size: 10 };
const child = Object.create(parent);
child.color = 'أزرق';
console.log(child.color, parent.color);
delete child.color;
console.log(child.color);
console.log(Object.hasOwn(child, 'color'));
console.log(child.size);
