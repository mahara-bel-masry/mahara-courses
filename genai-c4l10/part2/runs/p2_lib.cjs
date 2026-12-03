// Shared helpers for lesson 86 part 2: reports, triage, marking and gates
// on top of the part 1 mutation runner.
const fs = require('fs');
const path = require('path');
const { MUTANTS, FMT_MUTANTS, copyProj, runSuite, runAll, summaryLines } = require('./mut_lib.cjs');

const ALL = MUTANTS.concat(FMT_MUTANTS);

// Three boundary tests that close every surviving gap from part 1:
// the discount cap above thirty, the clamp above twenty, and a padded label.
const EXTRA_TESTS = `import { test, expect } from 'vitest';
const { clampQty, discount } = require('../src/pricing');
const { label } = require('../src/fmt');

test('discount caps the percentage at thirty', () => {
  expect(discount(100, 50)).toBe(70);
});

test('clampQty clamps quantities above twenty', () => {
  expect(clampQty(30)).toBe(20);
});

test('label trims padded names', () => {
  expect(label(' tea ', 5)).toBe('tea: 5');
});
`;

function strengthen(dir) {
  fs.writeFileSync(path.join(dir, 'tests', 'gaps.test.js'), EXTRA_TESTS);
}

// Render a deterministic mutation report: one section per file, one line
// per mutant with its verdict and note, then a totals line.
function renderReport(results) {
  const byFile = {};
  for (const r of results) (byFile[r.mut.file] = byFile[r.mut.file] || []).push(r);
  const lines = ['# mutation report', ''];
  for (const file of Object.keys(byFile).sort()) {
    lines.push('## ' + file);
    for (const r of byFile[file]) {
      const tag = r.mut.equivalent ? 'equivalent' : r.verdict;
      lines.push('- ' + r.mut.id + ' ' + tag + ' ' + r.mut.note);
    }
    lines.push('');
  }
  const s = summaryLines(results);
  lines.push('totals: killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
  return lines.join('\n') + '\n';
}

function writeReport(dir, results) {
  fs.writeFileSync(path.join(dir, 'report_mut.md'), renderReport(results));
}

// Survivors that need a decision: not equivalent, not an error.
function triage(results) {
  return results.filter((r) => r.verdict === 'survived' && !r.mut.equivalent);
}

module.exports = { ALL, EXTRA_TESTS, strengthen, renderReport, writeReport, triage, copyProj, runSuite, runAll, summaryLines };
