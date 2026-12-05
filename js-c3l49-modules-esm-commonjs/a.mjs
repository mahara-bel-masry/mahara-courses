import { fromB, readA } from './b.mjs';
export const fromA = 'a';
console.log('a_sees_b', fromB);
console.log('b_reads_a', readA());
