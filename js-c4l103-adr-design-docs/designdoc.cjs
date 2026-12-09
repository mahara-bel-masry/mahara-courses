'use strict';
function parse(text) {
  const sections = {};
  let cur = null;
  for (const line of String(text).split('\n')) {
    const h = line.match(/^##\s+(.+)$/);
    if (h) { cur = h[1].trim().toLowerCase(); sections[cur] = []; continue; }
    if (cur && line.trim()) sections[cur].push(line.trim());
  }
  return { sections, headings: Object.keys(sections) };
}
function lint(doc) {
  const problems = [];
  const ctx = doc.sections.context || [];
  const alts = doc.sections.alternatives || [];
  const trade = doc.sections.tradeoffs || [];
  const dec = doc.sections.decision || [];
  if (ctx.join(' ').split(/\s+/).filter(Boolean).length < 8) problems.push('short_context');
  if (alts.length < 2) problems.push('few_alternatives');
  if (trade.length < 1) problems.push('no_tradeoffs');
  if (dec.length !== 1) problems.push('decision_not_single');
  return problems;
}
const DOCS = [
`# Design doc: release gate
## Context
The team runs four checks by hand before every release and forgets one.
## Alternatives
A local script that runs the four checks in order.
A hosted service that runs them on every push.
## Tradeoffs
The local script is fast but depends on the machine.
## Decision
We start with the local script and measure how often it is skipped.`,
`# Design doc: decision records
## Context
Decisions are lost.
## Alternatives
A single wiki page.
## Tradeoffs
## Decision
Records live in the repo.
One folder per team.`,
];
module.exports = { parse, lint, DOCS };
