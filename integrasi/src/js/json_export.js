// Ekspor JSON Rapi — implementasi JavaScript

export function json_export(...args) {
  const [o]=args; return JSON.stringify(o);
}
