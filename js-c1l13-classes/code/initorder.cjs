'use strict';
// ترتيب التهيئة في الأب والابن
const log = [];
class P {
  f = log.push('حقل الأب');
  constructor() { log.push('منشئ الأب'); this.hook(); }
  hook() { log.push('hook الأب'); }
}
class Q extends P {
  g = log.push('حقل الابن');
  constructor() { log.push('قبل super'); super(); log.push('بعد super'); }
  hook() { log.push('hook الابن، g = ' + this.g); }
}
new Q();
console.log(log.join(' | '));
