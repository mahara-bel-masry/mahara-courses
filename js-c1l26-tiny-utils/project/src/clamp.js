export function clamp(value, min, max) {
  if (min > max) throw new RangeError('min is bigger than max');
  return Math.min(Math.max(value, min), max);
}
