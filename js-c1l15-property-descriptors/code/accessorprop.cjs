'use strict';
// get وset في كائن حرفي، والوصف فيه get وset بدل value
const o = {
  _t: 20,
  get temp() { return this._t; },
  set temp(v) { this._t = v; },
};
o.temp = 25;
console.log(o.temp);
const d = Object.getOwnPropertyDescriptor(o, 'temp');
console.log(Object.keys(d));
console.log(typeof d.get, typeof d.set, d.enumerable, d.configurable);
console.log(Object.keys(o));
