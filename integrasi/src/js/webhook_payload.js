// Payload Webhook — implementasi JavaScript

export function webhook_payload(...args) {
  const [n,h]=args; return {event:'spirometry.completed',pasien:n,hasil:h};
}
