import { test, expect } from 'vitest';
const { label } = require('../src/fmt');

test('label joins the name and the price', () => {
  expect(label('tea', 5)).toBe('tea: 5');
});
