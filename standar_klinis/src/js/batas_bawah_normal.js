// Batas Bawah Normal (LLN) — implementasi JavaScript

export function batas_bawah_normal(...args) {
  const [p,s]=args; return Math.round((p-1.645*s)*1000)/1000;
}
