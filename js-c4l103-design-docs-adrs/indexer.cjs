'use strict';
function build(adrs) {
  const sorted = adrs.slice().sort((a, b) => a.id - b.id);
  const active = sorted.filter((a) => a.status !== 'superseded' && a.status !== 'deprecated');
  const superseded = sorted.filter((a) => a.status === 'superseded');
  const chains = superseded.map((a) => {
    const next = sorted.find((b) => b.id > a.id && b.status === 'accepted');
    return { from: a.id, to: next ? next.id : null };
  });
  const lines = sorted.map((a) => `${a.id} ${a.status} ${a.title}`);
  return { sorted, active, superseded, chains, lines };
}
module.exports = { build };
