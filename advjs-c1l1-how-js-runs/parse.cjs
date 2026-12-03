const started = Date.now();
const rows = Array.from({ length: 300000 }, (_, i) => ({ id: i, name: "row-" + i, total: i * 1.5 }));
const payload = JSON.stringify(rows);
console.log("payload size", (payload.length / 1024 / 1024).toFixed(1), "MB");

const t0 = Date.now();
const back = JSON.parse(payload);
console.log("parse took", Date.now() - t0, "ms, rows", back.length);
console.log("total", Date.now() - started, "ms");
