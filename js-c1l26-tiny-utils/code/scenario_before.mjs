import { memoize, pick, groupBy, uniqueBy, chunk, clamp } from '../project/src/index.js';
const form = { theme: 'dark', retries: '9', pageSize: '3', tags: ['a', 'b', 'a'] };
const read = memoize((key, value) => value);
console.log('before first read:', read('retries', '9'));
console.log('before second read:', read('retries', '3'));
console.log('before cache size:', read.cache.size);
const kept = pick(form, ['tags']);
kept.tags.push('c');
console.log('before form tags:', form.tags.join(','));
console.log('before kept tags:', kept.tags.join(','));
try {
  chunk(form.tags, form.pageSize);
} catch (err) {
  console.log('before chunk name:', err.name);
  console.log('before chunk message:', err.message);
}
try {
  clamp(Number(form.retries), 5, 1);
} catch (err) {
  console.log('before clamp name:', err.name);
}
const rows = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
  { name: 'ali', team: 'api' },
];
const byTeam = groupBy(rows, (row) => row.team);
console.log('before group order:', Object.keys(byTeam).join(','));
console.log('before web count:', byTeam.web.length);
const picked = uniqueBy(rows, (row) => row.team);
console.log('before unique teams:', picked.map((row) => row.team).join(','));
console.log('before unique first name:', picked[0].name);
