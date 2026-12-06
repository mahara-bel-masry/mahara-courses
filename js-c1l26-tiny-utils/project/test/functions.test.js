import { describe, test, expect, vi } from 'vitest';
import { pipe, clamp, debounce } from '../src/index.js';

describe('pipe', () => {
  test('runs the functions from left to right', () => {
    const run = pipe((n) => n + 1, (n) => n * 2, (n) => `value ${n}`);
    expect(run(3)).toBe('value 8');
  });

  test('rejects an empty pipe', () => {
    expect(() => pipe()).toThrow(TypeError);
  });
});

describe('clamp', () => {
  test('keeps a value inside the range', () => {
    expect(clamp(5, 1, 10)).toBe(5);
  });

  test('pulls a value up to the minimum', () => {
    expect(clamp(-2, 1, 10)).toBe(1);
  });

  test('pulls a value down to the maximum', () => {
    expect(clamp(42, 1, 10)).toBe(10);
  });

  test('rejects a reversed range', () => {
    expect(() => clamp(1, 10, 1)).toThrow(RangeError);
  });
});

describe('debounce', () => {
  test('calls once after the wait', () => {
    vi.useFakeTimers();
    let calls = 0;
    const run = debounce(() => {
      calls += 1;
    }, 100);
    run();
    run();
    run();
    vi.advanceTimersByTime(99);
    expect(calls).toBe(0);
    vi.advanceTimersByTime(1);
    expect(calls).toBe(1);
    vi.useRealTimers();
  });

  test('cancel drops the waiting call', () => {
    vi.useFakeTimers();
    let calls = 0;
    const run = debounce(() => {
      calls += 1;
    }, 100);
    run();
    run.cancel();
    vi.advanceTimersByTime(200);
    expect(calls).toBe(0);
    vi.useRealTimers();
  });
});
