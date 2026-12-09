'use strict';
const SECTIONS = [['feat', 'Features'], ['fix', 'Fixes'], ['perf', 'Performance'], ['docs', 'Docs'], ['chore', 'Chores']];
const RE = /^([a-z]+)(?:\(([^)]+)\))?!?: (.+)$/;
function parseCommit(line) {
  const m = RE.exec(String(line).trim());
  if (!m) throw new Error('bad commit ' + line);
  return { type: m[1], scope: m[2] || null, subject: m[3], breaking: /!:/.test(String(line)) };
}
function build(commits) {
  const parsed = commits.map(parseCommit);
  const counts = {};
  for (const c of parsed) counts[c.type] = (counts[c.type] || 0) + 1;
  const lines = [];
  for (const [type, title] of SECTIONS) {
    const group = parsed.filter(c => c.type === type);
    if (!group.length) continue;
    lines.push('## ' + title);
    for (const c of group) lines.push('- ' + (c.scope ? c.scope + ': ' : '') + c.subject);
  }
  const breaking = parsed.filter(c => c.breaking).length;
  return { entries: parsed.length, counts, sections: lines.filter(l => l.startsWith('## ')).length, breaking, lines };
}
module.exports = { parseCommit, build, SECTIONS };
