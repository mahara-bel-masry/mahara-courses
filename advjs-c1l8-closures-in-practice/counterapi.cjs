// نمط الموديول: الحالة خاصة، والواجهة بس هي اللي برا
const counterModule = (function () {
  let count = 0;
  function inc() { count += 1; return count; }
  function get() { return count; }
  return { inc, get };
})();

counterModule.inc();
counterModule.inc();
console.log(counterModule.get());
console.log(Object.keys(counterModule));
console.log(counterModule.count);
