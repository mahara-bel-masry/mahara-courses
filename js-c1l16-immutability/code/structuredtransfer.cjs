'use strict';
// transfer بينقل الـbuffer بدل ما ينسخه، والأصل بيتفصل
const buf = new ArrayBuffer(8);
new Uint8Array(buf)[0] = 7;
const moved = structuredClone(buf, { transfer: [buf] });
console.log(buf.byteLength, moved.byteLength);
console.log(new Uint8Array(moved)[0], buf.detached);
const copy = structuredClone(moved);
console.log(copy.byteLength, moved.byteLength, copy !== moved);
