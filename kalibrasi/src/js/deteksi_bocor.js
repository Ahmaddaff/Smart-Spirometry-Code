// Deteksi Kebocoran — implementasi JavaScript

export function deteksi_bocor(...args) {
  return leak_rate(...args)>0.025;
}
