import { spawnSync } from 'node:child_process';
import fs from 'node:fs';

export const TSC5 = 'node_modules/typescript/bin/tsc';
export const TSC7 = 'node_modules/tsc7/bin/tsc';

export function run(compiler, args) {
  const r = spawnSync('node', [compiler, ...args], { encoding: 'utf8' });
  const out = (r.stdout || '') + (r.stderr || '');
  return { errors: (out.match(/error TS/g) || []).length, out, code: r.status };
}

export function runTimed(compiler, args) {
  const t0 = process.hrtime.bigint();
  const r = spawnSync('node', [compiler, ...args], { encoding: 'utf8' });
  const t1 = process.hrtime.bigint();
  const ms = Number(t1 - t0) / 1e6;
  const out = (r.stdout || '') + (r.stderr || '');
  return { ms, errors: (out.match(/error TS/g) || []).length, out, code: r.status };
}

export function project(name, files, tsconfig) {
  const dir = `tmp-${name}`;
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(`${dir}/src`, { recursive: true });
  for (const [f, src] of Object.entries(files)) fs.writeFileSync(`${dir}/${f}`, src);
  if (tsconfig) fs.writeFileSync(`${dir}/tsconfig.json`, JSON.stringify(tsconfig, null, 2));
  return dir;
}

export function clean(p) { fs.rmSync(p, { recursive: true, force: true }); }
