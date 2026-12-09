const b=require('./bench123.cjs');const kept=b.dropOutliers(b.RAW);
console.log('removed='+(b.RAW.length-kept.length));console.log('kept='+kept.length);console.log('kept_mean='+b.mean(kept));
