import { uniqueBy } from '../project/src/index.js';
const rows = [
  { id: 1, name: 'sara' },
  { id: 2, name: 'omar' },
  { id: 1, name: 'sara again' },
];
const unique = uniqueBy(rows, (row) => row.id);
console.log('unique length:', unique.length);
console.log('kept names:', unique.map((row) => row.name).join(','));
console.log('first wins:', unique[0].name);
const words = ['Tea', 'tea', 'coffee', 'COFFEE'];
const lowered = uniqueBy(words, (word) => word.toLowerCase());
console.log('lowered length:', lowered.length);
console.log('lowered list:', lowered.join(','));
const numbers = [1, 1, 2, 3, 3, 3];
console.log('numbers:', uniqueBy(numbers, (n) => n).join(','));
console.log('empty:', uniqueBy([], (n) => n).length);
console.log('source length:', rows.length);
