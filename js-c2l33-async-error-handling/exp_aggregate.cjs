const errs = [new Error('one'), new Error('two'), new Error('three')];
const agg = new AggregateError(errs, 'many');
console.log('aggregate', agg.errors.length);
agg.errors.forEach((e) => console.log('member', e.message));
