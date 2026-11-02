// Koreksi Volume ke BTPS — implementasi JavaScript

export function koreksi_btps(...args) {
  const [v,f]=args; return Math.round(v*f*1e4)/1e4;
}
