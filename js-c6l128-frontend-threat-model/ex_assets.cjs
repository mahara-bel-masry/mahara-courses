const {load}=require('./model.cjs');
const a=load('assets.json'),s=load('surfaces.json');
console.log('assets='+a.assets.length);
console.log('surfaces='+s.surfaces.length);
console.log('boundaries='+s.boundaries.length);
