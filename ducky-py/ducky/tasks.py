from __future__ import annotations
from dataclasses import dataclass, field, asdict
from datetime import date


@dataclass
class Task:
    description: str
    done: bool = False
    kind: str = field(default="T", init=False)

    def extra(self) -> str:
        return ""

    def __str__(self) -> str:
        return f"[{self.kind}][{'X' if self.done else ' '}] {self.description}{self.extra()}"

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(d: dict) -> "Task":
        kind = d.pop("kind", "T")
        cls = {"T": Todo, "D": Deadline, "E": Event}[kind]
        if "by" in d and d["by"]:
            d["by"] = date.fromisoformat(d["by"])
        return cls(**d)


@dataclass
class Todo(Task):
    pass


@dataclass
class Deadline(Task):
    by: date | None = None
    kind: str = field(default="D", init=False)

    def extra(self) -> str:
        return f" (by: {self.by:%d %b %Y})" if self.by else ""

    def to_dict(self) -> dict:
        d = asdict(self)
        d["by"] = self.by.isoformat() if self.by else None
        return d


@dataclass
class Event(Task):
    start: str = ""
    end: str = ""
    kind: str = field(default="E", init=False)

    def extra(self) -> str:
        return f" (from: {self.start} to: {self.end})"
