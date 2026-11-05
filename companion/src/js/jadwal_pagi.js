// Label Jadwal Pagi — implementasi JavaScript

export function jadwal_pagi(...args) {
  const [j]=args; return `Pukul ${String(j).padStart(2,'0')}:00 WIB`;
}
