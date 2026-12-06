import { spawnSync } from 'node:child_process';
import fs from 'node:fs';

export function buildEntry(name, source) {
  const entry = `src/exp-${name}.js`;
  const cfg = `exp-${name}.config.mjs`;
  const out = `dist-${name}`;
  fs.writeFileSync(entry, source);
  fs.writeFileSync(cfg, `export default { build: { outDir: '${out}', sourcemap: false, rollupOptions: { input: '${entry}', output: { entryFileNames: 'bundle.js', chunkFileNames: 'chunk-[name].js' } } } };\n`);
  fs.rmSync(out, { recursive: true, force: true });
  const r = spawnSync('node_modules/.bin/vite', ['build', '--config', cfg], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error(r.stderr || r.stdout);
  const js = fs.readFileSync(`${out}/bundle.js`, 'utf8');
  fs.rmSync(entry); fs.rmSync(cfg);
  return { js, dir: out, bytes: Buffer.byteLength(js) };
}

export function clean(dir) {
  fs.rmSync(dir, { recursive: true, force: true });
}
