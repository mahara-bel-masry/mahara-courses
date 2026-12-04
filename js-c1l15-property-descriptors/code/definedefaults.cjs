'use strict';
// defineProperty من غير تفاصيل بيحط false في كل حاجة
const o = {};
Object.defineProperty(o, 'id', { value: 7 });
console.log(Object.getOwnPropertyDescriptor(o, 'id'));
o.name = 'x';
console.log(Object.getOwnPropertyDescriptor(o, 'name'));
console.log(Object.keys(o), o.id);
