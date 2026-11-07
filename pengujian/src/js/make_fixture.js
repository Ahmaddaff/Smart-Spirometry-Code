// Buat Fixture Sampel — implementasi JavaScript

export function make_fixture(...args) {
  const [n,sr]=args; return Array.from({length:n},(_,i)=>({t_ms:Math.round(i*1000/sr*10)/10,flow_lps:Math.round(6*Math.max(0,1-i/n)*1000)/1000}));
}
