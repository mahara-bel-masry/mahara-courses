import { describe, it, expect, vi } from 'vitest';
import { clamp, chunk, pick, omit, groupBy, uniqueBy, pipe, memoize, debounce, deepClone } from '../src/index.js';

describe('tiny-utils', () => {
  it('clamp keeps the value inside the range', () => {
    expect(clamp(15, 0, 10)).toBe(10);
    expect(clamp(-3, 0, 10)).toBe(0);
    expect(clamp(4, 0, 10)).toBe(4);
  });
  it('chunk splits and keeps the tail', () => {
    expect(chunk([1, 2, 3, 4, 5, 6, 7], 3).map((c) => c.length)).toEqual([3, 3, 1]);
  });
  it('chunk rejects a bad size', () => {
    expect(() => chunk([1], 0)).toThrow(RangeError);
  });
  it('pick keeps only the asked keys', () => {
    expect(pick({ a: 1, b: 2, c: 3 }, ['a', 'c'])).toEqual({ a: 1, c: 3 });
  });
  it('pick drops a missing key', () => {
    expect(Object.keys(pick({ a: 1 }, ['a', 'zz']))).toEqual(['a']);
  });
  it('omit removes the listed keys', () => {
    expect(omit({ a: 1, b: 2, c: 3 }, ['b'])).toEqual({ a: 1, c: 3 });
  });
  it('groupBy builds a plain bucket table', () => {
    const g = groupBy(['aa', 'ab', 'bc'], (s) => s[0]);
    expect(g.a.length).toBe(2);
    expect(g.b.length).toBe(1);
  });
  it('groupBy survives a __proto__ key', () => {
    const g = groupBy(['__proto__'], (s) => s);
    expect(Object.keys(g)).toEqual(['__proto__']);
  });
  it('uniqueBy keeps the first of each key', () => {
    expect(uniqueBy([{ id: 1 }, { id: 2 }, { id: 1 }], (x) => x.id).length).toBe(2);
  });
  it('pipe runs left to right', () => {
    expect(pipe((x) => x + 1, (x) => x * 2, (x) => x - 3)(5)).toBe(9);
  });
  it('memoize calls the function once per key', () => {
    const fn = vi.fn((x) => x * 2);
    const m = memoize(fn);
    m(2); m(2); m(2);
    expect(fn).toHaveBeenCalledTimes(1);
  });
  it('memoize with two args keeps them apart', () => {
    const fn = vi.fn((a, b) => a + b);
    const m = memoize(fn);
    m(1, 2); m(2, 1);
    expect(fn).toHaveBeenCalledTimes(2);
  });
  it('debounce runs once for a burst', async () => {
    const fn = vi.fn();
    const d = debounce(fn, 10);
    d(); d(); d();
    await new Promise((r) => setTimeout(r, 40));
    expect(fn).toHaveBeenCalledTimes(1);
  });
  it('deepClone copies a cycle without looping', () => {
    const a = { name: 'a' };
    a.self = a;
    const b = deepClone(a);
    expect(b.self).toBe(b);
    expect(b).not.toBe(a);
  });
});
