import json
from pathlib import Path

from helpers.validator import LaundryError


class PenyimpananJSON:
    def __init__(self, path):
        self.path = Path(path)

    def muat(self):
        if not self.path.exists():
            return {}
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            raise LaundryError(f"Gagal membaca data: {e}")

    def simpan(self, data):
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            sementara = self.path.with_suffix(".tmp")
            sementara.write_text(json.dumps(data, indent=2), encoding="utf-8")
            sementara.replace(self.path)
        except OSError as e:
            raise LaundryError(f"Gagal menyimpan data: {e}")
