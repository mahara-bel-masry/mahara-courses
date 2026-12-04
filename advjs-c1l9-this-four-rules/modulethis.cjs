'use strict';
// المستوى الأعلى في الموديول والـIIFE
console.log(this === module.exports ? 'module.exports' : typeof this);

const fromIife = (function () {
  return this === undefined ? 'undefined' : typeof this;
})();
console.log(fromIife);

const fromCall = (function () {
  return this.label;
}).call({ label: 'ممرر' });
console.log(fromCall);

const holder = {
  label: 'الكائن',
  run() {
    return (function () {
      return this === undefined ? 'undefined' : this.label;
    })();
  },
};
console.log(holder.run());
