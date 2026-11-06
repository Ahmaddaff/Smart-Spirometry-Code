"""Ekspor JSON Rapi — implementasi Python."""


def json_export(*args, **kwargs):
    import json
    return json.dumps(args[0], ensure_ascii=False, sort_keys=True)
