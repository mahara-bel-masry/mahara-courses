import { describe, test, expect } from 'vitest';
import { chunk, uniqueBy, groupBy } from '../src/index.js';

describe('chunk', () => {
  test('splits into equal parts', () => {
    expect(chunk([1, 2, 3, 4], 2)).toEqual([[1, 2], [3, 4]]);
  });

  test('keeps the rest in the last part', () => {
    expect(chunk([1, 2, 3], 2)).toEqual([[1, 2], [3]]);
  });

  test('rejects a size of zero', () => {
    expect(() => chunk([1], 0)).toThrow(RangeError);
  });
});

describe('uniqueBy', () => {
  test('keeps the first item for every key', () => {
    const items = [
      { id: 1, name: 'a' },
      { id: 1, name: 'b' },
      { id: 2, name: 'c' },
    ];
    expect(uniqueBy(items, (item) => item.id).map((item) => item.name)).toEqual(['a', 'c']);
  });
});

describe('groupBy', () => {
  test('groups items by key', () => {
    const items = [
      { kind: 'a', value: 1 },
      { kind: 'b', value: 2 },
      { kind: 'a', value: 3 },
    ];
    expect(groupBy(items, (item) => item.kind)).toEqual({
      a: [{ kind: 'a', value: 1 }, { kind: 'a', value: 3 }],
      b: [{ kind: 'b', value: 2 }],
    });
  });

  test('passes the index to the key function', () => {
    expect(Object.keys(groupBy(['x', 'y', 'z'], (item, index) => (index < 2 ? 'first' : 'last')))).toEqual(['first', 'last']);
  });
});
