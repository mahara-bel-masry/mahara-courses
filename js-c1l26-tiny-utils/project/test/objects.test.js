import { describe, test, expect } from 'vitest';
import { deepClone, pick, omit } from '../src/index.js';

describe('deepClone', () => {
  test('copies nested objects without sharing them', () => {
    const source = { a: { b: 1 } };
    const copy = deepClone(source);
    copy.a.b = 2;
    expect(source.a.b).toBe(1);
  });

  test('copies dates and maps', () => {
    const when = new Date('2026-11-30T00:00:00.000Z');
    const copy = deepClone({ when, map: new Map([['a', 1]]) });
    expect(copy.when.getTime()).toBe(when.getTime());
    expect(copy.when).not.toBe(when);
    expect(copy.map.get('a')).toBe(1);
  });

  test('keeps a cycle from looping forever', () => {
    const source = { name: 'root' };
    source.self = source;
    const copy = deepClone(source);
    expect(copy.self).toBe(copy);
    expect(copy.self).not.toBe(source);
  });
});

describe('pick', () => {
  test('keeps only the listed keys', () => {
    expect(pick({ a: 1, b: 2, c: 3 }, ['a', 'c'])).toEqual({ a: 1, c: 3 });
  });

  test('ignores a key the object does not have', () => {
    expect(pick({ a: 1 }, ['a', 'b'])).toEqual({ a: 1 });
  });
});

describe('omit', () => {
  test('removes the listed keys', () => {
    expect(omit({ a: 1, b: 2 }, ['b'])).toEqual({ a: 1 });
  });

  test('ignores a key the object does not have', () => {
    expect(omit({ a: 1 }, ['b'])).toEqual({ a: 1 });
  });
});
