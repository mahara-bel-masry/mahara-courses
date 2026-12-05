const ids = [1, 2, 3];
console.log('parallel started', ids.length);
Promise.all(ids.map((id) => Promise.resolve(id))).then((vals) => {
  console.log('parallel done', vals.length);
});
console.log('after call');
