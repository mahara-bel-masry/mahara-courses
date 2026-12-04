// curry: الدالة بتستقبل باراميتر واحد كل مرة لحد ما العدد يكتمل
function curry(fn) {
  return function curried(...args) {
    if (args.length >= fn.length) return fn(...args);
    return (...next) => curried(...args, ...next);
  };
}
function volume(l, w, h) { return l * w * h; }
const curriedVolume = curry(volume);
console.log(curriedVolume(2)(3)(4));
console.log(curriedVolume(2, 3)(4));
console.log(curriedVolume(2)(3, 4));
