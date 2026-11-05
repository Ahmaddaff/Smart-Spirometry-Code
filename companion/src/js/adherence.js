// Persentase Kepatuhan — implementasi JavaScript

export function adherence(...args) {
  const [f]=args; return f.length?Math.round(f.filter(Boolean).length/f.length*1000)/10:0;
}
