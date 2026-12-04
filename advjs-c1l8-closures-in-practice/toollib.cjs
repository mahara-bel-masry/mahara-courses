// مكتبة أدوات صغيرة: دوال مساعدة خاصة وواجهة عامة
const tools = (function () {
  function clamp(n, min, max) { return Math.min(Math.max(n, min), max); }
  function pad(n) { return String(n).padStart(2, '0'); }
  return {
    percent(value, total) {
      const raw = Math.round((value / total) * 100);
      return clamp(raw, 0, 100) + '%';
    },
    clock(minutes) {
      return pad(Math.floor(minutes / 60)) + ':' + pad(minutes % 60);
    }
  };
})();

console.log(tools.percent(7, 9));
console.log(tools.percent(12, 9));
console.log(tools.clock(75));
console.log(tools.clamp);
