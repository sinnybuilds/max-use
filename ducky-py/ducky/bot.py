from __future__ import annotations
from datetime import date
from .tasks import Task, Todo, Deadline, Event
from .storage import Storage


class DuckyError(Exception):
    pass


class Ducky:
    def __init__(self, storage: Storage):
        self.storage = storage
        self.tasks: list[Task] = storage.load()

    def _index(self, arg: str) -> int:
        if not arg.strip().isdigit():
            raise DuckyError("Quack! Give me a task number, like: mark 2")
        i = int(arg) - 1
        if not 0 <= i < len(self.tasks):
            raise DuckyError(f"Quack! There's no task {arg.strip()}. You have {len(self.tasks)}.")
        return i

    def _add(self, task: Task) -> str:
        self.tasks.append(task)
        self.storage.save(self.tasks)
        return f"Got it. I've added:\n  {task}\nNow you have {len(self.tasks)} task(s)."

    def handle(self, line: str) -> str:
        cmd, _, arg = line.strip().partition(" ")
        cmd = cmd.lower()
        if not cmd:
            raise DuckyError("Quack? Say something!")
        if cmd == "list":
            if not self.tasks:
                return "Your list is empty."
            return "\n".join(f"{n}. {t}" for n, t in enumerate(self.tasks, 1))
        if cmd in ("mark", "unmark"):
            t = self.tasks[self._index(arg)]
            t.done = cmd == "mark"
            self.storage.save(self.tasks)
            return ("Nice! Marked as done:" if t.done else "OK, marked as not done:") + f"\n  {t}"
        if cmd == "delete":
            t = self.tasks.pop(self._index(arg))
            self.storage.save(self.tasks)
            return f"Removed:\n  {t}\nNow you have {len(self.tasks)} task(s)."
        if cmd == "todo":
            if not arg.strip():
                raise DuckyError("Quack! A todo needs a description.")
            return self._add(Todo(arg.strip()))
        if cmd == "deadline":
            desc, sep, by = arg.partition(" /by ")
            if not sep or not desc.strip():
                raise DuckyError("Usage: deadline <what> /by <yyyy-mm-dd>")
            try:
                when = date.fromisoformat(by.strip())
            except ValueError:
                raise DuckyError("Dates look like 2026-12-25.") from None
            return self._add(Deadline(desc.strip(), by=when))
        if cmd == "event":
            desc, s1, rest = arg.partition(" /from ")
            start, s2, end = rest.partition(" /to ")
            if not (s1 and s2 and desc.strip()):
                raise DuckyError("Usage: event <what> /from <start> /to <end>")
            return self._add(Event(desc.strip(), start=start.strip(), end=end.strip()))
        if cmd == "find":
            hits = [(n, t) for n, t in enumerate(self.tasks, 1) if arg.lower() in t.description.lower()]
            return "\n".join(f"{n}. {t}" for n, t in hits) or "No matching tasks."
        if cmd == "due":
            pending = sorted((t for t in self.tasks if isinstance(t, Deadline) and not t.done and t.by),
                             key=lambda t: t.by)
            return "\n".join(f"- {t}" for t in pending) or "Nothing due. Go touch grass."
        if cmd == "help":
            return HELP
        raise DuckyError(f"Quack? I don't know '{cmd}'. Type help.")


HELP = """Commands:
  todo <what>
  deadline <what> /by <yyyy-mm-dd>
  event <what> /from <start> /to <end>
  list | due | find <word>
  mark <n> | unmark <n> | delete <n>
  bye"""
