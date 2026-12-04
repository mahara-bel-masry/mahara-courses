'use strict';
// الـclass مش بيتنده من غير new
class User {
  constructor(name) { this.name = name; }
}
function Legacy(name) { this.name = name; }
try { User('سلمى'); } catch (e) { console.log(e.constructor.name, e.message); }
try { Legacy('سلمى'); } catch (e) { console.log(e.constructor.name); }
function Safe(name) {
  if (!new.target) return new Safe(name);
  this.name = name;
}
console.log(Safe('عمر').name, Safe('عمر') instanceof Safe);
console.log(new User('سلمى').name);
