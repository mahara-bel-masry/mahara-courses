// الكود المرن: النداء المباشر بياخد الكائن العام
function leak() {
  this.owner = 'sloppy';
  return typeof this.owner;
}
console.log(leak());
console.log(globalThis.owner);
