import tempfile
import unittest
from pathlib import Path
from ducky.bot import Ducky, DuckyError
from ducky.storage import Storage


class BotTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "d.json"
        self.bot = Ducky(Storage(self.path))

    def tearDown(self):
        self.dir.cleanup()

    def test_add_list_mark_delete(self):
        self.bot.handle("todo read notes")
        self.bot.handle("deadline EE2211 tutorial /by 2026-12-25")
        self.bot.handle("event CS2113 demo /from Mon 2pm /to 4pm")
        out = self.bot.handle("list")
        self.assertIn("1. [T][ ] read notes", out)
        self.assertIn("(by: 25 Dec 2026)", out)
        self.assertIn("[E][ ] CS2113 demo (from: Mon 2pm to: 4pm)", out)
        self.assertIn("[T][X]", self.bot.handle("mark 1"))
        self.bot.handle("delete 3")
        self.assertEqual(len(self.bot.tasks), 2)

    def test_persists(self):
        self.bot.handle("deadline lab /by 2026-12-20")
        self.bot.handle("mark 1")
        again = Ducky(Storage(self.path))
        self.assertEqual(str(again.tasks[0]), "[D][X] lab (by: 20 Dec 2026)")

    def test_errors(self):
        for bad in ["", "todo", "mark x", "mark 5", "deadline x", "deadline x /by tomorrow", "blah"]:
            with self.subTest(bad=bad), self.assertRaises(DuckyError):
                self.bot.handle(bad)

    def test_find_and_due(self):
        self.bot.handle("deadline b /by 2026-12-30")
        self.bot.handle("deadline a /by 2026-12-20")
        self.bot.handle("todo buy milk")
        self.assertEqual(self.bot.handle("find MILK"), "3. [T][ ] buy milk")
        due = self.bot.handle("due").splitlines()
        self.assertTrue(due[0].startswith("- [D][ ] a"))

    def test_corrupt_file(self):
        self.path.write_text("not json")
        self.assertEqual(Ducky(Storage(self.path)).tasks, [])
        self.assertTrue(self.path.with_suffix(".bak").exists())


if __name__ == "__main__":
    unittest.main()
