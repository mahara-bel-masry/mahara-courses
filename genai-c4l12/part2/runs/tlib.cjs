// Shared helpers for lesson 88 part 2: scratch projects, suite runs with
// options, and trace inspection for the recorded fixtures/trace runs.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');

const SRC = path.join(__dirname, 'proj_e2e');

// Copy the project to a scratch dir and link the installed dependencies in,
// so recorded runs never touch the original and stay isolated.
function copyProj() {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'e2e88p2-'));
  for (const d of ['site', 'tests']) {
    fs.mkdirSync(path.join(dst, d), { recursive: true });
    for (const f of fs.readdirSync(path.join(SRC, d))) fs.copyFileSync(path.join(SRC, d, f), path.join(dst, d, f));
  }
  for (const f of ['package.json', 'playwright.config.js', 'fixtures.js']) fs.copyFileSync(path.join(SRC, f), path.join(dst, f));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(SRC, 'node_modules'))) {
    fs.symlinkSync(path.join(SRC, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  return dst;
}

function addFile(dir, rel, body) {
  fs.writeFileSync(path.join(dir, rel), body);
}

// Run the suite on a scratch project with optional extra cli args, and
// return the failed/passed/flaky counts from the line reporter.
function runPw(dir, args) {
  const r = cp.spawnSync(process.execPath, [path.join(SRC, 'node_modules', '@playwright', 'test', 'cli.js'), 'test'].concat(args || []), {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*[A-Za-z]/g, '');
  const pick = (re) => {
    const m = out.match(re);
    return m ? parseInt(m[1], 10) : 0;
  };
  return { code: r.status, failed: pick(/(\d+) failed/), passed: pick(/(\d+) passed/), flaky: pick(/(\d+) flaky/), raw: out };
}

// List a zip's entry names, sorted, without external tools.
function zipNames(file) {
  const buf = fs.readFileSync(file);
  const names = [];
  // walk central directory from the end record
  const eocdSig = Buffer.from([0x50, 0x4b, 0x05, 0x06]);
  let eocd = -1;
  for (let p = buf.length - 22; p >= 0; p--) {
    if (buf.slice(p, p + 4).equals(eocdSig)) { eocd = p; break; }
  }
  const total = buf.readUInt16LE(eocd + 10);
  let off = buf.readUInt32LE(eocd + 16);
  for (let n = 0; n < total; n++) {
    const nameLen = buf.readUInt16LE(off + 28);
    const extraLen = buf.readUInt16LE(off + 30);
    const commentLen = buf.readUInt16LE(off + 32);
    names.push(buf.slice(off + 46, off + 46 + nameLen).toString('utf8'));
    off += 46 + nameLen + extraLen + commentLen;
  }
  return names.sort();
}

module.exports = { copyProj, addFile, runPw, zipNames, SRC };
