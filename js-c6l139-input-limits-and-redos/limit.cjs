const MAX = 200;
function tooLong(s) { return s.length > MAX; }
function shapeOk(s) { return /^(\w{1,20})( \w{1,20}){0,5}$/.test(s); }
module.exports = { MAX, tooLong, shapeOk };
