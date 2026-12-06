export function pipe(...fns) {
  if (fns.length === 0) throw new TypeError('pipe needs at least one function');
  return function piped(input) {
    return fns.reduce((value, fn) => fn(value), input);
  };
}
