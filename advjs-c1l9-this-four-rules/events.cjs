'use strict';
// المستمعين: اللي بينادي هو اللي بيحدد
const { EventEmitter } = require('events');
const bus = new EventEmitter();
const state = { name: 'الحافلة' };

bus.on('ping', function () {
  console.log('plain:', this === undefined ? 'undefined' : this.name);
});
bus.emit('ping');

const bound = function () {
  console.log('bound:', this.name);
}.bind(state);
bus.on('ping', bound);
bus.emit('ping');

bus.off('ping', function () {}.bind(state));
bus.emit('ping');
