function mb() { return (process.memoryUsage().heapUsed / 1048576).toFixed(1); }
const kept = [];
console.log("start:", mb(), "MB");
for (let i = 0; i < 20000; i++) {
  const payload = "x".repeat(200);
  kept.push(() => payload.length);
}
console.log("after 20k closures:", mb(), "MB");
kept.length = 0;
console.log("after dropping refs:", mb(), "MB");
