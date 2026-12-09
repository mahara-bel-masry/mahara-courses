const b=require('./bench123.cjs');const first=b.RAW[0];const rest=b.RAW.slice(1);
console.log('first_run='+first);console.log('warm_mean='+b.mean(rest));
