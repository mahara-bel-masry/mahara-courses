const t0 = Date.now();
const late = [];
for (let i = 0; i < 20; i += 1) setTimeout(() => { late.push(Date.now() - t0 - 5); }, 5);
const end = Date.now() + 50;
while (Date.now() < end) {}
setTimeout(() => {
  console.log('count', late.length);
  console.log('lateness first', late[0]);
  console.log('lateness last', late[late.length - 1]);
}, 60);
