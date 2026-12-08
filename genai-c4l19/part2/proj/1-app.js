function bump(n) {
  const next = n + 1;
  document.getElementById('count').textContent = String(next);
  return next;
}
function load() {
  return fetch('/data.json').then(function (r) {
    return r.json();
  }).then(function (data) {
    document.getElementById('status').textContent = data.label;
    return data.rows.length;
  });
}
window.bump = bump;
window.load = load;
bump(41);
load();
