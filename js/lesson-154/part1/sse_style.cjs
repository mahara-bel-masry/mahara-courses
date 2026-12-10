// SSE: one long response, browser reconnects, no resume of missed events.
function runStream(feed) {
  let connects = 1, reconnects = 0, missed = 0, received = 0;
  for (const step of feed) {
    if (step === 'drop') { reconnects += 1; connects += 1; continue; }
    if (step === 'message') { received += 1; continue; }
    if (step === 'gap') { missed += 1; }
  }
  return { connects, reconnects, missed, received };
}
module.exports = { runStream };
