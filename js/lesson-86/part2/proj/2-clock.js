'use strict';
// ساعة وهمية صغيرة: بتمسك الوقت والمؤقتات، ومفيش أي مكتبة خارجية.
class FakeClock {
  constructor(start = 0) {
    this.t = start;
    this.seq = 0;
    this.q = new Map();
    this.cancelled = 0;
    this.fired = 0;
  }
  now() { return this.t; }
  setTimeout(fn, ms) { const id = ++this.seq; this.q.set(id, { id, at: this.t + ms, fn, every: null }); return id; }
  setInterval(fn, ms) { const id = ++this.seq; this.q.set(id, { id, at: this.t + ms, fn, every: ms }); return id; }
  clear(id) { if (this.q.delete(id)) this.cancelled += 1; }
  pendingCount() { return this.q.size; }
  next() {
    let best = null;
    for (const item of this.q.values()) {
      if (best === null || item.at < best.at || (item.at === best.at && item.id < best.id)) best = item;
    }
    return best;
  }
  fireOne() {
    const item = this.next();
    if (item === null) return false;
    this.t = item.at;
    if (item.every === null) this.q.delete(item.id);
    else item.at = this.t + item.every;
    item.fn();
    this.fired += 1;
    return true;
  }
  advance(ms) {
    const end = this.t + ms;
    let fired = 0;
    for (;;) {
      const item = this.next();
      if (item === null || item.at > end) break;
      this.fireOne();
      fired += 1;
    }
    this.t = end;
    return fired;
  }
  runAll(limit = 1000) {
    let fired = 0;
    while (this.q.size > 0 && fired < limit) { this.fireOne(); fired += 1; }
    return fired;
  }
}
module.exports = { FakeClock };
