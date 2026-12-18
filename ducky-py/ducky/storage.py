import json
from pathlib import Path
from .tasks import Task


class Storage:
    def __init__(self, path: str | Path):
        self.path = Path(path)

    def load(self) -> list[Task]:
        if not self.path.exists():
            return []
        try:
            return [Task.from_dict(d) for d in json.loads(self.path.read_text())]
        except (ValueError, KeyError, TypeError):
            # A corrupt file should not crash the bot; start fresh and keep a backup.
            self.path.rename(self.path.with_suffix(".bak"))
            return []

    def save(self, tasks: list[Task]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps([t.to_dict() for t in tasks], indent=2))
