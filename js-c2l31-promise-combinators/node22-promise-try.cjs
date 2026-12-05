// Loaded with `node -r` on Node 22, where Promise.try is not built in yet.
// Native in Node 24+. This shim only adds the missing method; it changes nothing on Node 24+.
if (typeof Promise.try !== 'function') {
  Promise.try = (fn, ...args) => new Promise((resolve) => resolve(fn(...args)));
}
