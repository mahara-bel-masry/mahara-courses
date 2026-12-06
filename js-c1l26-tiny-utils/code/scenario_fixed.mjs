import { memoize, deepClone, groupBy, uniqueBy, chunk, clamp } from '../project/src/index.js';
const form = { theme: 'dark', retries: '9', pageSize: '3', tags: ['a', 'b', 'a'] };
const read = memoize((key, value) => value, (key, value) => key + ':' + value);
console.log('after first read:', read('retries', '9'));
console.log('after second read:', read('retries', '3'));
console.log('after cache size:', read.cache.size);
const kept = deepClone(form);
kept.tags.push('c');
console.log('after form tags:', form.tags.join(','));
console.log('after kept tags:', kept.tags.join(','));
const pageSize = Number(form.pageSize);
console.log('after page size type:', typeof pageSize);
const pages = chunk(form.tags, pageSize);
console.log('after page count:', pages.length);
console.log('after last page:', pages[pages.length - 1].join(','));
console.log('after clamp:', clamp(Number(form.retries), 1, 5));
const rows = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
  { name: 'ali', team: 'api' },
];
const byTeam = groupBy(rows, (row) => row.team);
console.log('after group order:', Object.keys(byTeam).sort().join(','));
console.log('after web count:', byTeam.web.length);
const picked = uniqueBy(rows, (row) => row.team);
console.log('after unique teams:', picked.map((row) => row.team).join(','));
console.log('after unique first name:', picked[0].name);
