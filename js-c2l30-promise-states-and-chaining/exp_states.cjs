class Tiny {
  constructor(executor) {
    this.state = 'pending';
    this.value = undefined;
    const settle = (next) => (v) => {
      if (this.state !== 'pending') { console.log('second settle ignored'); return; }
      this.state = next;
      this.value = v;
    };
    executor(settle('fulfilled'), settle('rejected'));
  }
}
const a = new Tiny((ok, fail) => { ok('value'); fail('again'); });
console.log('a state', a.state, 'value', a.value);
const b = new Tiny((ok, fail) => { fail('boom'); });
console.log('b state', b.state, 'value', b.value);
const c = new Tiny(() => {});
console.log('c state', c.state);
