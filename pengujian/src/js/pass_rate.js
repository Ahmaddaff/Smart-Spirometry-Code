// Tingkat Kelulusan — implementasi JavaScript

export function pass_rate(...args) {
  const [p,t]=args; return t?Math.round(p/t*1000)/10:0;
}
