'use strict';
// method خاصة بعلامة # وstatic خاصة كمان
class Mailer {
  #clean(s) { return s.trim().toLowerCase(); }
  static #made = 0;
  constructor() { Mailer.#made += 1; }
  send(addr) { return 'to:' + this.#clean(addr); }
  static get made() { return Mailer.#made; }
}
const m = new Mailer();
new Mailer();
console.log(m.send('  Ali@X.com '));
console.log(Mailer.made, typeof m.clean);
console.log(Object.getOwnPropertyNames(Mailer.prototype));
