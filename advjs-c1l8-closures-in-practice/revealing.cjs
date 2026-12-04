// revealing module pattern: التعريف جوه، والكشف في الآخر
const formatter = (function () {
  const sep = ' | ';
  function clean(s) { return String(s).trim(); }
  function join(a, b) { return clean(a) + sep + clean(b); }
  return { join: join };
})();

console.log(formatter.join('  عمر ', ' القاهرة '));
console.log(formatter.clean);
