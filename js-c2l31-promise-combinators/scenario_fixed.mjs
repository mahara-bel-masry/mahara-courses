const finished = [];
const rendered = [];
const failed = [];
const load = (name, ms, ok) => new Promise((resolve, reject) => setTimeout(() => {
  finished.push(name);
  if (ok) resolve(name + ' data');
  else reject(new Error(name + ' failed'));
}, ms));

const results = await Promise.allSettled([load('user', 10, true), load('stats', 15, false), load('rows', 20, true)]);
for (const item of results) {
  if (item.status === 'fulfilled') rendered.push(item.value);
  else failed.push(item.reason.message);
}

console.log('error message:', failed.join(','));
console.log('finished count:', finished.length);
console.log('rendered count:', rendered.length);
console.log('rendered list:', rendered.join(','));
