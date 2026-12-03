console.log(Symbol('k') === Symbol('k'));
console.log(Symbol.for('k') === Symbol.for('k'));
const m = new Map();
m.set({ id: 1 }, 'a');
m.set({ id: 1 }, 'b');
console.log(m.size);
