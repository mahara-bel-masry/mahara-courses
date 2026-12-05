const finished = [];
const rendered = [];
const load = (name, ms, ok) => new Promise((resolve, reject) => setTimeout(() => {
  finished.push(name);
  if (ok) resolve(name + ' data');
  else reject(new Error(name + ' failed'));
}, ms));

try {
  const parts = await Promise.all([load('user', 10, true), load('stats', 15, false), load('rows', 20, true)]);
  parts.forEach((p) => rendered.push(p));
} catch (err) {
  console.log('error message:', err.message);
}

await new Promise((resolve) => setTimeout(resolve, 40));
console.log('finished count:', finished.length);
console.log('rendered count:', rendered.length);
