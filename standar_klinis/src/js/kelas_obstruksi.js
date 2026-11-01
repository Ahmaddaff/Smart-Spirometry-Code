// Kelas Obstruksi GOLD — implementasi JavaScript

export function kelas_obstruksi(...args) {
  const [p,r]=args; if(r>=70)return 'Normal'; if(p>=80)return 'GOLD 1'; if(p>=50)return 'GOLD 2'; if(p>=30)return 'GOLD 3'; return 'GOLD 4';
}
