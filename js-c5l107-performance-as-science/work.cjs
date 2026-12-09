'use strict';
// Two ways to remove duplicates from the same fixed input.
const INPUT = [];
for (let i = 0; i < 1500; i = i + 1) INPUT.push((i * 7) % 900);

function dedupeIncludes() {
  const out = [];
  for (const x of INPUT) if (!out.includes(x)) out.push(x);
  return out.length;
}

function dedupeSet() {
  return new Set(INPUT).size;
}

module.exports = { INPUT, dedupeIncludes, dedupeSet };
