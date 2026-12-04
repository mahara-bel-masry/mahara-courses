'use strict';
// freeze بيمنع الإضافة والتغيير والمسح، وبيرجع نفس الكائن
const user = { name: 'Ali', age: 30 };
const same = Object.freeze(user);
console.log(same === user, Object.isFrozen(user));
const t = (f) => { try { f(); return 'ok'; } catch (e) { return e.constructor.name; } };
console.log(t(() => { user.age = 31; }), t(() => { user.city = 'x'; }));
console.log(t(() => { delete user.name; }));
console.log(user);
