// Deteksi Puncak — implementasi JavaScript

export function detect_peak(...args) {
  const [v]=args; if(!v.length)return [0,-1]; let i=0; for(let k=1;k<v.length;k++) if(v[k]>v[i]) i=k; return [v[i],i];
}
