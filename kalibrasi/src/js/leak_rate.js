// Laju Kebocoran — implementasi JavaScript

export function leak_rate(...args) {
  const [a,b,d]=args; return d?Math.round(Math.abs(b-a)/d*1e4)/1e4:0;
}
