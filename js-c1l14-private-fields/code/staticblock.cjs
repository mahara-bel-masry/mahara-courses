'use strict';
// static block بيشتغل مرة واحدة وقت تعريف الـclass
const log = [];
class Cfg {
  static #env;
  static items = (log.push('field'), 1);
  static {
    log.push('block1');
    Cfg.#env = 'prod';
  }
  static { log.push('block2'); }
  static env() { return Cfg.#env; }
}
console.log(log);
console.log(Cfg.env());
