const html='<div><h1>Title</h1><ul><li>a</li><li>b</li><li>c</li></ul></div>';
console.log('html_bytes='+Buffer.byteLength(html));console.log('tags='+(html.match(/<\//g)||[]).length);
