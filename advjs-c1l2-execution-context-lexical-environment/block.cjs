{
  let inner = "block only";
  var leaked = "escapes the block";
  console.log(inner);
}
console.log(leaked);
console.log(typeof inner);
console.log(inner);
