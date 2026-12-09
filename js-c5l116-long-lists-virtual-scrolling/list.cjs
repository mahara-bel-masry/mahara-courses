const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function visibleCount(rec) { return Math.ceil(rec.viewport_px / rec.row_height_px); }
function windowOf(rec, firstRow) {
  const n = visibleCount(rec);
  const start = Math.max(0, firstRow - rec.buffer);
  const end = Math.min(rec.total_rows, firstRow + n + rec.buffer);
  return { start, end, count: end - start, offsetPx: start * rec.row_height_px };
}
module.exports = { load, visibleCount, windowOf };
