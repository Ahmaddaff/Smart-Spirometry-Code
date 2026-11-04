// Validitas Keseluruhan — implementasi JavaScript

export function manuver_valid(...args) {
  const [d,p,s,a,b]=args; return acceptability(d,p,s)&&repeatability(a,b);
}
