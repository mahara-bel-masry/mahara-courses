function note(level, text) {
  if (level === 'info') { console.info(text); return; }
  if (level === 'warn') { console.warn(text); return; }
  console.log(text);
}
function slowLoad() {
  return fetch('/slow.json').then(function (r) {
    return r.json();
  }).then(function (data) {
    return data.items.length;
  });
}
window.probe = { note: note, slowLoad: slowLoad };
note('log', 'probe ready');
note('info', 'probe waiting');
slowLoad().then(function (n) {
  note('warn', 'probe items ' + n);
});
