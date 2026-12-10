// WebSocket: one connection, server pushes, resume after drop.
function runSocket(feed) {
  let connects = 1, reconnects = 0, missed = 0, received = 0;
  for (const step of feed) {
    if (step === 'drop') { reconnects += 1; connects += 1; continue; }
    if (step === 'message') { received += 1; continue; }
    if (step === 'gap') { missed += 0; }
  }
  return { connects, reconnects, missed, received };
}
module.exports = { runSocket };
