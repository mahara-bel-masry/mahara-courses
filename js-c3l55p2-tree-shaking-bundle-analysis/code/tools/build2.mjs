import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import zlib from 'node:zlib';

export function buildEntry(name, source, opts = {}) {
  const minify = opts.minify !== false;
  const manifest = opts.manifest === true;
  const entry = `src/exp-${name}.js`;
  const cfg = `exp-${name}.config.mjs`;
  const out = `dist-${name}`;
  fs.writeFileSync(entry, source);
  const b = { outDir: out, sourcemap: false, minify,
    rollupOptions: { input: entry, output: { entryFileNames: 'bundle.js', chunkFileNames: 'chunk-[name].js' } } };
  if (manifest) b.manifest = true;
  fs.writeFileSync(cfg, `export default { build: ${JSON.stringify(b)} };\n`);
  fs.rmSync(out, { recursive: true, force: true });
  const r = spawnSync('node_modules/.bin/vite', ['build', '--config', cfg], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error(r.stderr || r.stdout);
  const js = fs.readFileSync(`${out}/bundle.js`, 'utf8');
  const buf = Buffer.from(js);
  const gz = zlib.gzipSync(buf).length;
  const br = zlib.brotliCompressSync(buf).length;
  const chunks = fs.readdirSync(out).filter((f) => f.endsWith('.js'));
  let man = null;
  const mp = `${out}/.vite/manifest.json`;
  if (fs.existsSync(mp)) man = JSON.parse(fs.readFileSync(mp, 'utf8'));
  fs.rmSync(entry); fs.rmSync(cfg);
  return { js, dir: out, bytes: buf.length, gzip: gz, brotli: br, chunks, manifest: man };
}

export function clean(dir) { fs.rmSync(dir, { recursive: true, force: true }); }
