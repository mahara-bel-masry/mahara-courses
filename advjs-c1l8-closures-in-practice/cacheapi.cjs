// الغلاف المكاش: نفس الواجهة، لكن النداء المتكرر مش بيوصل للمصدر
function fetchUser(id) {
  fetchUser.calls += 1;
  return { id, name: 'user-' + id };
}
fetchUser.calls = 0;

function withCache(fn) {
  const cache = new Map();
  function wrapped(id) {
    if (!cache.has(id)) cache.set(id, fn(id));
    return cache.get(id);
  }
  wrapped.invalidate = (id) => cache.delete(id);
  return wrapped;
}

const getUser = withCache(fetchUser);
console.log(getUser(1));
console.log(getUser(1));
console.log(fetchUser.calls);
getUser.invalidate(1);
getUser(1);
console.log(fetchUser.calls);
