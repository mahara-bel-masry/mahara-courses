'use strict';
// writable false بيمنع التغيير، والوضع الصارم بيرمي
const o = {};
Object.defineProperty(o, 'pi', { value: 3.14, writable: false });
try { o.pi = 3; } catch (e) { console.log(e.constructor.name); }
console.log(o.pi);
console.log(Reflect.set(o, 'pi', 3));
console.log(Reflect.defineProperty(o, 'pi', { value: 3 }));
console.log(Reflect.defineProperty(o, 'pi', { value: 3.14 }));
