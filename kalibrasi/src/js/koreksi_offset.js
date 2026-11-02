// Koreksi Flow dengan Offset — implementasi JavaScript

export function koreksi_offset(...args) {
  const [v,o]=args; return Math.round((v-o)*1e4)/1e4;
}
