'use strict';
// نفس الـclass مكتوب بإيدك
class Pt {
  constructor(x) { this.x = x; }
  twice() { return this.x * 2; }
}
function PtHand(x) {
  if (!new.target) throw new TypeError('محتاج new');
  this.x = x;
}
Object.defineProperty(PtHand.prototype, 'twice', {
  value: function () { return this.x * 2; },
  writable: true, enumerable: false, configurable: true,
});
Object.defineProperty(PtHand, 'prototype', { writable: false });
console.log(new Pt(4).twice(), new PtHand(4).twice());
try { PtHand(1); } catch (e) { console.log(e.constructor.name); }
const dClass = Object.getOwnPropertyDescriptor(Pt.prototype, 'twice');
const dHand = Object.getOwnPropertyDescriptor(PtHand.prototype, 'twice');
console.log(dClass.enumerable === dHand.enumerable, dClass.writable === dHand.writable);
console.log(Object.getOwnPropertyDescriptor(Pt, 'prototype').writable);
