'use strict';
// الخصائص الجاهزة واللي في الـclass لها أوصافها الخاصة
console.log(Object.getOwnPropertyDescriptor(Math, 'PI'));
console.log(Object.getOwnPropertyDescriptor(Object.prototype, 'toString').enumerable);
class K { m() {} static s() {} }
const d = Object.getOwnPropertyDescriptor(K.prototype, 'm');
console.log(d.writable, d.enumerable, d.configurable);
console.log(Object.getOwnPropertyDescriptor(K, 'prototype'));
