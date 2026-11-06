"""Payload Webhook — implementasi Python."""


def webhook_payload(*args, **kwargs):
    nama, hasil = args
    return {'event':'spirometry.completed','pasien':nama,'hasil':hasil}
