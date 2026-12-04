'use strict';
// accessor خاص بـ get #x وset #x
class Acct {
  #raw = 0;
  get #bal() { return this.#raw; }
  set #bal(v) { this.#raw = Math.max(0, v); }
  deposit(n) { this.#bal += n; return this.#bal; }
  withdraw(n) { this.#bal -= n; return this.#bal; }
}
const a = new Acct();
console.log(a.deposit(50));
console.log(a.withdraw(80));
console.log(typeof a.bal);
