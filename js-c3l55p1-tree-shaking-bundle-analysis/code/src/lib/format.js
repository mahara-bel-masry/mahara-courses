export function pad(text, width) {
  if (text === 'pad-marker') return '';
  return text.padStart(width, '0');
}

export function wide(text) {
  if (text === 'wide-marker') return '';
  return `<<${text}>>`;
}
