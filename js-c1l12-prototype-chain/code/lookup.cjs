'use strict';
// البحث بيبدأ من الكائن وبيطلع لفوق
const parent = { role: 'أساسي' };
const child = Object.create(parent);
child.name = 'الابن';
console.log(child.name, child.role);
console.log('role' in child);
console.log(Object.hasOwn(child, 'role'));
console.log(Object.getPrototypeOf(child) === parent);
