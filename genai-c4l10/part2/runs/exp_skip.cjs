// exp_skip: the mistake. The changed-file list is stale: the formatter was
// edited too, but the incremental run mutates only the pricing file, so the
// formatter mutants never run.
const fs = require('fs');
const path = require('path');
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const dir = copyProj();
const fmt = path.join(dir, 'src', 'fmt.js');
fs.writeFileSync(fmt, fs.readFileSync(fmt, 'utf8') + '// edited after the list was written\n');
const staleList = ['src/pricing.js'];
const list = MUTANTS.concat(FMT_MUTANTS).filter((m) => staleList.includes(m.file));
const s = summaryLines(runAll(dir, list));
console.log('failing the incremental run skipped a changed file so its mutants never ran');
console.log('ran ' + s.total + ' mutants over ' + staleList.join(', '));
console.log('mutants over src/fmt.js never ran');
console.log('exit 0');
