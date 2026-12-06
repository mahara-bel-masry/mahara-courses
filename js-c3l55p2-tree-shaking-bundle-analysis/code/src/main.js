import { add } from './lib/math.js';
import { pad } from './lib/format.js';

document.querySelector('#out').textContent = pad(String(add(2, 3)), 4);
