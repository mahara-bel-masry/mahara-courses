function compute(rows) {
  const first = rows[0];
  return first.total.toFixed(2);
}

function normalize(rows) {
  return compute(rows);
}

function readData() {
  return [{ name: "order-1" }];
}

normalize(readData());
