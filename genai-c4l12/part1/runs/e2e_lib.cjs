// Shared helpers for lesson 88 part 1: open the shipped cart page in real
// headless Chrome, and scratch-project helpers for the recorded runs.
const fs = require('fs');
const os = require('os');
const path = require('path');
const cp = require('child_process');
const { pathToFileURL } = require('url');
const { chromium } = require('./proj_e2e/node_modules/@playwright/test');

const SRC = path.join(__dirname, 'proj_e2e');

function pageUrl() {
  return pathToFileURL(path.join(SRC, 'site', 'cart.html')).href;
}

async function openPage() {
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.goto(pageUrl());
  return { browser, page };
}

// Copy the project to a scratch dir and link the installed dependencies in,
// so recorded runs never touch the original and stay isolated.
function copyProj() {
  const dst = fs.mkdtempSync(path.join(os.tmpdir(), 'e2e88-'));
  for (const d of ['site', 'tests']) {
    fs.mkdirSync(path.join(dst, d), { recursive: true });
    for (const f of fs.readdirSync(path.join(SRC, d))) fs.copyFileSync(path.join(SRC, d, f), path.join(dst, d, f));
  }
  for (const f of ['package.json', 'playwright.config.js']) fs.copyFileSync(path.join(SRC, f), path.join(dst, f));
  fs.mkdirSync(path.join(dst, 'node_modules'), { recursive: true });
  for (const dep of fs.readdirSync(path.join(SRC, 'node_modules'))) {
    fs.symlinkSync(path.join(SRC, 'node_modules', dep), path.join(dst, 'node_modules', dep), 'dir');
  }
  fs.mkdirSync(path.join(dst, 'node_modules', '.bin'), { recursive: true });
  return dst;
}

function addFile(dir, rel, body) {
  fs.writeFileSync(path.join(dir, rel), body);
}

// Run the suite on a scratch project and return the failed/passed counts.
function runPw(dir) {
  const r = cp.spawnSync(process.execPath, [path.join(SRC, 'node_modules', '@playwright', 'test', 'cli.js'), 'test'], {
    cwd: dir,
    env: { ...process.env, FORCE_COLOR: '0', CI: '1' },
    encoding: 'utf8',
  });
  const out = ((r.stdout || '') + (r.stderr || '')).replace(/\x1b\[[0-9;]*[A-Za-z]/g, '');
  const pick = (re) => {
    const m = out.match(re);
    return m ? parseInt(m[1], 10) : 0;
  };
  return { code: r.status, failed: pick(/(\d+) failed/), passed: pick(/(\d+) passed/) };
}

module.exports = { pageUrl, openPage, copyProj, addFile, runPw };
