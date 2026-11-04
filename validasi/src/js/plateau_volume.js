// Cek Plateau Volume — implementasi JavaScript

export function plateau_volume(...args) {
  const [v,t]=args; if(v.length<10)return false; const tail=v.slice(-10); return Math.max(...tail)-Math.min(...tail)<=t;
}
