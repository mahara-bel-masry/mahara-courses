'use strict';
// enumerable false بيخفي الخاصية من الحلقات والنسخ، مش من الكائن
const o = { a: 1 };
Object.defineProperty(o, 'hid', { value: 2, enumerable: false });
console.log(Object.keys(o), JSON.stringify(o));
for (const k in o) console.log('for in', k);
console.log({ ...o });
console.log(Object.getOwnPropertyNames(o));
console.log(o.hid, 'hid' in o, o.propertyIsEnumerable('hid'));
