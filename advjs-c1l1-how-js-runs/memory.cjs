function mb(x) { return (x / 1024 / 1024).toFixed(1) + " MB"; }

console.log("start", mb(process.memoryUsage().heapUsed));

const kept = [];
for (let i = 0; i < 5; i++) {
  kept.push(new Array(100000).fill(i));
  console.log("after batch", i + 1, mb(process.memoryUsage().heapUsed));
}

for (let i = 0; i < 5; i++) {
  let temp = new Array(200000).fill(i);
  if (i === 4) console.log("temp alive", mb(process.memoryUsage().heapUsed));
}

kept.length = 0;
setTimeout(() => console.log("after release", mb(process.memoryUsage().heapUsed)), 50);
