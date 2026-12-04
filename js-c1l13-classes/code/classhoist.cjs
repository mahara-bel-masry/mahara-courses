'use strict';
// الـclass مش بيترفع زي function declaration
console.log(typeof early);
function early() { return 1; }
try { new Late(); } catch (e) { console.log(e.constructor.name); }
class Late {}
console.log(typeof Late);
try { console.log(typeof Later); } catch (e) { console.log(e.constructor.name); }
class Later {}
