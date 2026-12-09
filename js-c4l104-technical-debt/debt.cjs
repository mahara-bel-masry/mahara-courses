'use strict';
const MARKERS = ['TODO', 'FIXME'];
function scan(files) {
  const perFile = files.map((f) => {
    const todo = (f.text.match(/\bTODO\b/g) || []).length;
    const fixme = (f.text.match(/\bFIXME\b/g) || []).length;
    const long = f.text.split('\n').filter((l) => l.trim().length > 60).length;
    return { name: f.name, todo, fixme, markers: todo + fixme, long };
  });
  return {
    perFile,
    markers: perFile.reduce((s, r) => s + r.markers, 0),
    todo: perFile.reduce((s, r) => s + r.todo, 0),
    fixme: perFile.reduce((s, r) => s + r.fixme, 0),
    long: perFile.reduce((s, r) => s + r.long, 0),
  };
}
const FILES = [
  { name: 'a.cjs', text: 'TODO add a test\nFIXME this branch is wrong\n' },
  { name: 'b.cjs', text: 'TODO rename this\n' },
  { name: 'c.cjs', text: 'FIXME slow path\nTODO cache the result\n' },
  { name: 'd.cjs', text: 'const x = 1;\n' },
  { name: 'e.cjs', text: 'TODO split this file\n' },
  { name: 'f.cjs', text: 'FIXME duplicate code here\nTODO remove the flag\n' },
];
module.exports = { scan, FILES, MARKERS };
