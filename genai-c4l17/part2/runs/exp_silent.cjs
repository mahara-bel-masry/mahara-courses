'use strict';
// measured mistake two of the author side: fixing in silence with no replies
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const noteCount = notes.split('## note').filter(function (b) { return b.trim().length > 0; }).length;
const silentReplies = [];
if (silentReplies.length === noteCount) throw new Error('the silent fix still carried replies');
console.log('failing the module was fixed in silence and the reviewer could not confirm a single note');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const replyCount = replies.split('## reply').filter(function (b) { return b.trim().length > 0; }).length;
if (replyCount !== noteCount) throw new Error('the written replies do not cover the notes');
console.log('the fix is writing a reply for every note so the second review can close it');
