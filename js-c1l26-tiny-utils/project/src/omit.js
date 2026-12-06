export function omit(obj, keys) {
  const out = {};
  const skip = new Set(keys);
  for (const key of Object.keys(obj)) if (!skip.has(key)) out[key] = obj[key];
  return out;
}
