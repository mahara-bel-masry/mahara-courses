'use strict';
const HIDDEN = Symbol('hidden');
const LOCKED = 'level';
const CONFIGS = [
  { name: 'من غير بروكسي', proxy: false },
  { name: 'بروكسي للقراءة', proxy: true, read: true },
  { name: 'بروكسي للقراءة والكتابة', proxy: true, read: true, write: true },
  { name: 'بروكسي مع حماية', proxy: true, read: true, write: true, has: true, lock: true },
];
const OPS = [
  { name: 'قراءة عادية', kind: 'read', key: 'name' },
  { name: 'قراءة رمز', kind: 'read', key: HIDDEN },
  { name: 'كتابة عادية', kind: 'write', key: 'name', value: 'تاني' },
  { name: 'كتابة على مقفول', kind: 'write', key: LOCKED, value: 2 },
  { name: 'فحص وجود', kind: 'has', key: 'name' },
];
module.exports = { HIDDEN, LOCKED, CONFIGS, OPS };
