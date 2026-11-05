// Format Tanggal Indonesia — implementasi JavaScript

export function format_tanggal(...args) {
  const [y,m,d]=args, B=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']; return `${String(d).padStart(2,'0')} ${B[m-1]} ${y}`;
}
