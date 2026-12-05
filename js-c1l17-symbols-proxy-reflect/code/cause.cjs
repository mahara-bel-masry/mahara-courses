'use strict';
const { CONFIGS } = require('./data.cjs');
const { TESTS } = require('./check.cjs');
const BASE = CONFIGS[3];
const DOORS = [
  { test: 'الرمز مابيظهرش في المفاتيح', door: 'string' },
  { test: 'الرمز بيتقرا بالرمز', door: 'define' },
  { test: 'البروكسي بيسجل القراءة', door: 'get' },
  { test: 'البروكسي بيسجل الكتابة', door: 'set' },
  { test: 'الحماية بترفض المقفول', door: 'lock' },
  { test: 'الفحص بيسجل', door: 'has' },
];
const DOOR_NAMES = ['string', 'define', 'get', 'set', 'lock', 'has'];
function closed(door) {
  const c = Object.assign({}, BASE);
  if (door === 'string') c.define = 'string';
  if (door === 'define') c.define = false;
  if (door === 'get') c.read = false;
  if (door === 'set') c.write = false;
  if (door === 'lock') c.lock = false;
  if (door === 'has') c.has = false;
  return c;
}
function result(index, door) { return TESTS[index].fn(closed(door)); }
function ownDoorClosed(index) { return result(index, DOORS[index].door); }
function otherDoorClosed(index) {
  const other = DOORS[index].door === 'has' ? 'get' : 'has';
  return result(index, other);
}
function withoutSymbol() {
  return TESTS.map((t) => t.fn(closed('define')));
}
module.exports = { DOORS, DOOR_NAMES, closed, ownDoorClosed, otherDoorClosed, withoutSymbol };
