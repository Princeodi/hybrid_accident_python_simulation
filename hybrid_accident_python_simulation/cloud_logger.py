import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


class CloudLogger:
    def __init__(self, output_file: Path, firebase_url: str = ""):
        self.output_file = output_file
        self.output_file.parent.mkdir(parents=True, exist_ok=True)
        self.firebase_url = firebase_url.rstrip("/")

    def log_local(self, record: dict):
        with self.output_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    def log_firebase(self, record: dict):
        if not self.firebase_url:
            return {"enabled": False, "status": "SKIPPED"}

        url = (
            f"{self.firebase_url}/accident_events/"
            f"{record['event_id']}.json"
        )

        data = json.dumps(record).encode("utf-8")

        request = Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="PUT",
        )

        try:
            with urlopen(request, timeout=10) as response:
                return {"enabled": True, "status": response.status}
        except (HTTPError, URLError, TimeoutError) as exc:
            return {
                "enabled": True,
                "status": "ERROR",
                "error": str(exc),
            }

    def log(self, record: dict):
        self.log_local(record)
        return self.log_firebase(record)
