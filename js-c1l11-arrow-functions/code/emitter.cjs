'use strict';
// مصغر emitter: ربط handlers بـarrow وبـbind
class Emitter {
  handlers = [];
  on(fn) {
    this.handlers.push(fn);
  }
  emit(v) {
    return this.handlers.map((h) => h(v));
  }
}
const logger = {
  prefix: '>',
  show(v) {
    return this.prefix + v;
  },
};
const e = new Emitter();
e.on((v) => logger.show(v));
e.on(logger.show.bind(logger));
console.log(e.emit('a'));
e.on(logger.show);
try { e.emit('b'); } catch (err) { console.log(err.constructor.name); }
