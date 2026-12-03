const started = Date.now();

console.log("first line");
setTimeout(() => console.log("timer fired after", Date.now() - started, "ms"), 0);

let spins = 0;
while (Date.now() - started < 800) spins++;

console.log("busy loop done after", Date.now() - started, "ms");
