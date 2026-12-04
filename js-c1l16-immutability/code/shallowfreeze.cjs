'use strict';
// freeze سطحي، الكائن الداخلي لسه بيتغير
const state = { title: 'app', tags: ['a'], meta: { views: 1 } };
Object.freeze(state);
state.tags.push('b');
state.meta.views += 1;
console.log(state.tags, state.meta.views);
console.log(Object.isFrozen(state), Object.isFrozen(state.tags));
console.log(Object.isFrozen(state.meta));
