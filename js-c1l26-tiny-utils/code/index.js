export const clamp = (v, lo, hi) => (v < lo ? lo : v > hi ? hi : v);

export const chunk = (arr, size) => {
  if (!Number.isInteger(size) || size < 1) throw new RangeError('size must be a positive integer');
  const out = [];
  for (let i = 0; i < arr.length; i += size) out.push(arr.slice(i, i + size));
  return out;
};

export const pick = (obj, keys) => keys.reduce((acc, k) => (k in obj ? ((acc[k] = obj[k]), acc) : acc), {});

export const omit = (obj, keys) => {
  const drop = new Set(keys);
  return Object.keys(obj).reduce((acc, k) => (drop.has(k) ? acc : ((acc[k] = obj[k]), acc)), {});
};

export const groupBy = (arr, keyOf) => {
  const out = Object.create(null);
  for (const item of arr) {
    const k = String(keyOf(item));
    (out[k] ||= []).push(item);
  }
  return out;
};

export const uniqueBy = (arr, keyOf) => {
  const seen = new Set();
  return arr.filter((item) => {
    const k = keyOf(item);
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });
};

export const pipe = (...fns) => (input) => fns.reduce((v, fn) => fn(v), input);

export const memoize = (fn) => {
  const cache = new Map();
  const wrapped = (...args) => {
    const key = args.length === 1 ? args[0] : JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const value = fn(...args);
    cache.set(key, value);
    return value;
  };
  wrapped.cache = cache;
  return wrapped;
};

export const debounce = (fn, ms) => {
  let timer = null;
  let calls = 0;
  const wrapped = (...args) => {
    calls += 1;
    if (timer) clearTimeout(timer);
    timer = setTimeout(() => { timer = null; fn(...args); }, ms);
    return calls;
  };
  wrapped.flush = () => { if (timer) { clearTimeout(timer); timer = null; } };
  return wrapped;
};

export const deepClone = (value, seen = new WeakMap()) => {
  if (value === null || typeof value !== 'object') return value;
  if (seen.has(value)) return seen.get(value);
  if (value instanceof Date) return new Date(value.getTime());
  if (value instanceof Map) {
    const m = new Map();
    seen.set(value, m);
    for (const [k, v] of value) m.set(k, deepClone(v, seen));
    return m;
  }
  if (value instanceof Set) {
    const s = new Set();
    seen.set(value, s);
    for (const v of value) s.add(deepClone(v, seen));
    return s;
  }
  const out = Array.isArray(value) ? [] : Object.create(Object.getPrototypeOf(value));
  seen.set(value, out);
  for (const k of Object.keys(value)) out[k] = deepClone(value[k], seen);
  return out;
};
