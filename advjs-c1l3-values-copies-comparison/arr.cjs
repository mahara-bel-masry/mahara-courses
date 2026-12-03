const rows = [{ id: 1 }, { id: 2 }];
const copy = rows.slice();
copy[0].id = 99;
console.log(rows[0].id, copy[0].id);
console.log(rows === copy);
