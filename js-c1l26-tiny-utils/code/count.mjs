import { execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, rmSync } from 'node:fs';
const bin = process.env.VITEST_BIN || '/downloads/work/w155/env/node_modules/vitest/vitest.mjs';
execFileSync(process.execPath, [bin, 'run', '--reporter=json', '--outputFile=out/raw.json'], { stdio: 'ignore' });
const r = JSON.parse(readFileSync('out/raw.json', 'utf8'));
writeFileSync('out/tests.txt', ['tests: ' + r.numTotalTests, 'passed: ' + r.numPassedTests, 'failed: ' + r.numFailedTests, 'suites: ' + r.numTotalTestSuites].join('\n') + '\n');
rmSync('out/raw.json', { force: true });
