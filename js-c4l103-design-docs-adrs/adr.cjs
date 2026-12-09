'use strict';
const REQUIRED = ['status', 'context', 'decision', 'consequences'];
const HEAD = /^#\s+ADR-(\d+):\s*(.+)$/;
function parse(text) {
  const lines = String(text).split('\n');
  const head = lines.find((l) => HEAD.test(l)) || '';
  const m = head.match(HEAD);
  const sections = {};
  let cur = null;
  for (const line of lines) {
    const h = line.match(/^##\s+(.+)$/);
    if (h) { cur = h[1].trim().toLowerCase(); sections[cur] = []; continue; }
    if (cur && line.trim()) sections[cur].push(line.trim());
  }
  const statusLine = (sections.status || [''])[0].toLowerCase();
  return {
    id: m ? Number(m[1]) : null,
    title: m ? m[2].trim() : '',
    sections,
    status: statusLine,
    decisionLines: (sections.decision || []).length,
  };
}
function validate(adr) {
  const missing = REQUIRED.filter((s) => !(adr.sections[s] && adr.sections[s].length));
  const ok = adr.id !== null && missing.length === 0 && adr.decisionLines === 1;
  return { missing, decisionLines: adr.decisionLines, ok };
}
const FIXTURES = [
`# ADR-1: Use a single gate script
## Status
accepted
## Context
Every check ran by hand and results drifted.
## Decision
One script runs all checks and prints pass or fail.
## Consequences
A failing check stops the release.`,
`# ADR-2: Keep the changelog in the repo
## Status
accepted
## Context
Release notes were written in chat and lost.
## Decision
The changelog file is the only source of release notes.
## Consequences
Every merge needs one changelog line.`,
`# ADR-3: Tag every release
## Status
superseded
## Context
Builds were shipped without a marker in git.
## Decision
Every release gets an annotated tag.
## Consequences
Old builds can be rebuilt from a tag.`,
`# ADR-4: Store decision records beside the code
## Status
proposed
## Context
Design notes lived in a folder nobody opened.
## Decision
Each decision record lives next to the code it changes.`,
`# ADR-5: Run the release gate on every branch
## Status
accepted
## Context
The gate ran only on the main branch.
## Decision
The same gate runs on every branch.
## Consequences
Branch builds cost more time.`,
];
module.exports = { parse, validate, REQUIRED, FIXTURES };
