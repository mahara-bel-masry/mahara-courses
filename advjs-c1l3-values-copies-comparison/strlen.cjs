const s = 'ab\u{1F600}';
console.log(s.length);
console.log([...s].length);
console.log(s.slice(0, 3).length);
