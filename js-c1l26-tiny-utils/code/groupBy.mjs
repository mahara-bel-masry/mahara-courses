import { groupBy } from '../project/src/index.js';
const people = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
];
const byTeam = groupBy(people, (person) => person.team);
console.log('groups:', Object.keys(byTeam).join(','));
console.log('web count:', byTeam.web.length);
console.log('api count:', byTeam.api.length);
console.log('first web name:', byTeam.web[0].name);
const numbers = [1, 2, 3, 4, 5];
const byParity = groupBy(numbers, (n) => (n % 2 === 0 ? 'even' : 'odd'));
console.log('odd list:', byParity.odd.join(','));
console.log('even list:', byParity.even.join(','));
const byLetter = groupBy(['apple', 'avocado', 'banana'], (word) => word[0]);
console.log('letter keys:', Object.keys(byLetter).join(','));
console.log('a words:', byLetter.a.length);
console.log('empty input keys:', Object.keys(groupBy([], (n) => n)).length);
