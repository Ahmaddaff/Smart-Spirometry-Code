// Zona Peringatan — implementasi JavaScript

export function zona_peringatan(...args) {
  const [p]=args; if(p>=80)return 'Hijau'; if(p>=50)return 'Kuning'; return 'Merah';
}
