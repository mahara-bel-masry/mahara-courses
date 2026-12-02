// Shared helpers for lesson 86 part 1: a small hand-rolled mutation runner.
// A mutant is a pinned string replacement over one source file. The runner
// applies it in place, runs the vitest suite, restores the file, and reads
// the verdict from the exit code and the parsed summary lines.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');

const ROOT = __dirname;
const PROJ = path.join(ROOT, 'proj_mut');
const VITEST = path.join(PROJ, 'node_modules', 'vitest', 'vitest.mjs');

// Pinned mutant catalog. find must occur exactly once in its file.
const MUTANTS = [
  { id: 'm1', file: 'src/pricing.js', find: 'if (s >= 250) return 0;', replace: 'if (s > 250) return 0;', note: 'free shipping boundary' },
  { id: 'm2', file: 'src/pricing.js', find: 'return 25;', replace: 'return 0;', note: 'shipping fee becomes free' },
  { id: 'm3', file: 'src/pricing.js', find: 's += lineTotal(it.price, it.qty);', replace: 's -= lineTotal(it.price, it.qty);', note: 'sum flips to subtraction' },
  { id: 'm4', file: 'src/pricing.js', find: 'Math.round((s * pct) / 100)', replace: 'Math.floor((s * pct) / 100)', note: 'rounding drops to floor' },
  { id: 'm5', file: 'src/pricing.js', find: 'if (pct > 30) pct = 30;', replace: '', note: 'discount cap removed' },
  { id: 'm6', file: 'src/pricing.js', find: 'if (qty > 20) return 20;', replace: 'if (qty > 99) return 20;', note: 'quantity clamp slides up' },
  { id: 'm7', file: 'src/pricing.js', find: 'if (qty < 1) return 1;', replace: 'if (qty < 0) return 1;', note: 'low clamp admits zero' },
  { id: 'm8', file: 'src/pricing.js', find: 'if (qty > 20) return 20;', replace: 'if (qty >= 21) return 20;', note: 'equivalent for integer quantities', equivalent: true },
  { id: 'm9', file: 'src/pricing.js', find: '(s * pct) / 100', replace: '(s * pct) * 100', note: 'division flips to multiplication' },
  { id: 'm10', file: 'src/pricing.js', find: 'if (s >= 250) return 0;', replace: 'if (s >= 300) return 0;', note: 'free shipping threshold slides up' },
];

// Mutants over the receipt formatter, used by the score-blindness demo.
const FMT_MUTANTS = [
  { id: 'f1', file: 'src/fmt.js', find: 'const n = name.trim();', replace: 'const n = name;', note: 'trim removed' },
  { id: 'f2', file: 'src/fmt.js', find: "return n + ': ' + price;", replace: "return n + ' :' + price;", note: 'separator mirrored' },
];

function copyProj(extra) {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'cob86-'));
  fs.mkdirSync(path.join(dst, 'src'), { recursive: true });
  fs.mkdirSync(path.join(dst, 'tests'), { recursive: true });
  for (const f of fs.readdirSync(path.join(PROJ, 'src'))) fs.copyFileSync(path.join(PROJ, 'src', f), path.join(dst, 'src', f));
  for (const f of fs.readdirSync(path.join(PROJ, 'tests'))) fs.copyFileSync(path.join(PROJ, 'tests', f), path.join(dst, 'tests', f));
  fs.copyFileSync(path.join(PROJ, 'package.json'), path.join(dst, 'package.json'));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(PROJ, 'node_modules'))) {
    fs.symlinkSync(path.join(PROJ, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  if (extra) for (const [rel, body] of Object.entries(extra)) fs.writeFileSync(path.join(dst, rel), body);
  return dst;
}

// Run vitest in dir and parse the summary line, all three shapes:
// pass-only, failed | passed, and all-failed.
function runSuite(dir, opts) {
  opts = opts || {};
  const args = [VITEST, 'run', '--dir', 'tests'];
  if (opts.only) args.push(opts.only);
  const r = cp.spawnSync(process.execPath, args, {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*m/g, '');
  const lf = out.split('\n').find((l) => /^\s*Test Files\s/.test(l));
  const lt = out.split('\n').find((l) => /^\s*Tests\s/.test(l));
  const pick = (l, word) => {
    if (!l) return null;
    const m = l.match(new RegExp('(\\d+) ' + word));
    return m ? Number(m[1]) : 0;
  };
  let failing = null;
  const fm = out.match(/×\s+(.+)/);
  if (fm) failing = fm[1].trim();
  return {
    code: r.status,
    ran: !!lt,
    filesPassed: pick(lf, 'passed'),
    filesFailed: pick(lf, 'failed'),
    testsPassed: pick(lt, 'passed'),
    testsFailed: pick(lt, 'failed'),
    failing,
  };
}

// Apply a mutant, run the suite, restore. Verdicts: killed (the suite
// failed on the mutated code), survived (the suite stayed green), or
// error (the mutated code never let the suite run).
function classify(dir, mut, buggy) {
  const file = path.join(dir, mut.file);
  const orig = fs.readFileSync(file, 'utf8');
  const hits = orig.split(mut.find).length - 1;
  if (hits !== 1) throw new Error('mutant ' + mut.id + ' find occurs ' + hits + ' times');
  fs.writeFileSync(file, orig.replace(mut.find, mut.replace));
  if (buggy) fs.writeFileSync(file, orig); // the slip: restore before running
  let r;
  try {
    r = runSuite(dir);
  } finally {
    fs.writeFileSync(file, orig);
  }
  if (!r.ran) return { mut, verdict: 'error', r };
  if (r.filesFailed > 0 && r.testsFailed === 0) return { mut, verdict: 'error', r };
  return { mut, verdict: r.code === 0 ? 'survived' : 'killed', r };
}

function runAll(dir, list, buggy) {
  return list.map((m) => classify(dir, m, buggy));
}

function summaryLines(results) {
  const killed = results.filter((x) => x.verdict === 'killed').length;
  const survived = results.filter((x) => x.verdict === 'survived').length;
  const errors = results.filter((x) => x.verdict === 'error').length;
  const fair = results.filter((x) => !x.mut.equivalent && x.verdict !== 'error');
  const fairKilled = fair.filter((x) => x.verdict === 'killed').length;
  return {
    killed, survived, errors,
    total: results.length,
    raw: Math.round((killed / results.length) * 100),
    fairScore: Math.round((fairKilled / fair.length) * 100),
  };
}

module.exports = { ROOT, PROJ, VITEST, MUTANTS, FMT_MUTANTS, copyProj, runSuite, classify, runAll, summaryLines };
