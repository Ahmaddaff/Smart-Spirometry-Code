// Hari Berturut-turut — implementasi JavaScript

export function streak(...args) {
  const [f]=args; let n=0; for(let i=f.length-1;i>=0&&f[i];i--) n++; return n;
}
