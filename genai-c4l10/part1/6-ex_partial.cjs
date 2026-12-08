function makeClock(start) {
  let now = start;
  const q = [];
  return {
    now: function () { return now; },
    setTimeout: function (fn, delay) { q.push({ at: now + delay, fn: fn, period: null }); },
    setInterval: function (fn, period) { q.push({ at: now + period, fn: fn, period: period }); },
    pending: function () { return q.length; },
    advance: function (ms) {
      const target = now + ms;
      let fired = 0;
      for (;;) {
        q.sort(function (x, y) { return x.at - y.at; });
        const t = q[0];
        if (!t || t.at > target) { break; }
        now = t.at;
        t.fn();
        fired += 1;
        if (t.period) { t.at = t.at + t.period; } else { q.shift(); }
      }
      now = target;
      return fired;
    }
  };
}

const c = makeClock(0);
let a = 0;
let b = 0;
let t = 0;
c.setInterval(function () { a += 1; }, 100);
c.setInterval(function () { b += 1; }, 250);
c.setTimeout(function () { t += 1; }, 300);

const f1 = c.advance(100);
console.log('step1_fired=' + f1 + ' a=' + a + ' b=' + b + ' t=' + t + ' now=' + c.now());
const f2 = c.advance(100);
console.log('step2_fired=' + f2 + ' a=' + a + ' b=' + b + ' t=' + t + ' now=' + c.now());
const f3 = c.advance(100);
console.log('step3_fired=' + f3 + ' a=' + a + ' b=' + b + ' t=' + t + ' now=' + c.now());
console.log('pending=' + c.pending());
const f4 = c.advance(200);
console.log('step4_fired=' + f4 + ' a=' + a + ' b=' + b + ' t=' + t + ' now=' + c.now());

const d = makeClock(0);
let da = 0;
let db = 0;
let dt = 0;
d.setInterval(function () { da += 1; }, 100);
d.setInterval(function () { db += 1; }, 250);
d.setTimeout(function () { dt += 1; }, 300);
const single = d.advance(500);
console.log('single_fired=' + single + ' a=' + da + ' b=' + db + ' t=' + dt + ' now=' + d.now());
console.log('same=' + ((da === a && db === b && dt === t) ? 'yes' : 'no'));
