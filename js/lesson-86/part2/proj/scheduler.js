'use strict';
// الشغل اللي بيتجدول: كل دالة بتاخد الساعة من بره، ومش بتعمل ساعة جواها.
function retry(clock, task, { times, gap }) {
  const log = [];
  let left = times;
  const step = () => {
    left -= 1;
    const ok = task(left);
    log.push({ at: clock.now(), left, ok });
    if (!ok && left > 0) clock.setTimeout(step, gap);
  };
  clock.setTimeout(step, gap);
  return log;
}
function debounce(clock, fn, wait) {
  let id = null;
  return function call(value) {
    if (id !== null) clock.clear(id);
    id = clock.setTimeout(() => { id = null; fn(value); }, wait);
    return id;
  };
}
function chain(clock, steps, gap) {
  let i = 0;
  const run = () => {
    i += 1;
    if (i < steps) clock.setTimeout(run, gap);
  };
  clock.setTimeout(run, gap);
  return () => i;
}
module.exports = { retry, debounce, chain };
