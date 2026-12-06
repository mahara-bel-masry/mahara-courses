import { describe, test, expect } from 'vitest';
import { memoize } from '../src/index.js';

describe('memoize', () => {
  test('calls the function once for the same argument', () => {
    let calls = 0;
    const double = memoize((n) => {
      calls += 1;
      return n * 2;
    });
    expect(double(2)).toBe(4);
    expect(double(2)).toBe(4);
    expect(calls).toBe(1);
  });

  test('keeps one entry per argument', () => {
    const double = memoize((n) => n * 2);
    double(1);
    double(2);
    double(1);
    expect(double.cache.size).toBe(2);
  });

  test('keyFn decides the key', () => {
    let calls = 0;
    const sum = memoize(
      (a, b) => {
        calls += 1;
        return a + b;
      },
      (a, b) => `${a}:${b}`,
    );
    expect(sum(1, 2)).toBe(3);
    expect(sum(1, 2)).toBe(3);
    expect(calls).toBe(1);
  });
});
