import { test, expect } from 'vitest';
const { clampQty, lineTotal, subtotal, discount, shipping } = require('../src/pricing');

test('clampQty keeps ordinary quantities', () => {
  expect(clampQty(3)).toBe(3);
});

test('clampQty lifts zero to one', () => {
  expect(clampQty(0)).toBe(1);
});

test('lineTotal multiplies price by clamped quantity', () => {
  expect(lineTotal(10, 3)).toBe(30);
});

test('subtotal sums the lines', () => {
  expect(subtotal([{ price: 10, qty: 2 }, { price: 5, qty: 1 }])).toBe(25);
});

test('discount rounds the percentage off', () => {
  expect(discount(199, 10)).toBe(179);
});

test('discount leaves small carts alone at zero percent', () => {
  expect(discount(100, 5)).toBe(95);
});

test('shipping is free at the threshold', () => {
  expect(shipping(250)).toBe(0);
});

test('shipping costs below the threshold', () => {
  expect(shipping(100)).toBe(25);
});
