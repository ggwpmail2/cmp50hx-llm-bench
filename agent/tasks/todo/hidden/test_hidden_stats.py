import json
import os
import subprocess
import sys
import tempfile
import unittest

from todo.cli import main
from todo.store import Store


class Stats(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        os.unlink(self.path)
        self.store = Store(self.path)

    def cli(self, *argv):
        lines = []
        rc = main(list(argv), out=lines.append, store=self.store)
        return rc, lines

    def fill(self):
        self.cli("add", "a", "--tag", "w")
        self.cli("add", "b", "--tag", "w", "--tag", "x")
        self.cli("add", "c")
        self.cli("done", "2")

    def test_text(self):
        self.fill()
        rc, lines = self.cli("stats")
        self.assertEqual(rc, 0)
        self.assertEqual(lines, ["total: 3, done: 1, pending: 2"])

    def test_json(self):
        self.fill()
        _, lines = self.cli("stats", "--json")
        self.assertEqual(json.loads("\n".join(lines)), {"total": 3, "done": 1, "pending": 2})

    def test_tag(self):
        self.fill()
        _, lines = self.cli("stats", "--tag", "w")
        self.assertEqual(lines, ["total: 2, done: 1, pending: 1"])
        _, lines = self.cli("stats", "--tag", "x", "--json")
        self.assertEqual(json.loads("\n".join(lines)), {"total": 1, "done": 1, "pending": 0})

    def test_empty(self):
        _, lines = self.cli("stats")
        self.assertEqual(lines, ["total: 0, done: 0, pending: 0"])

    def test_subprocess(self):
        env = dict(os.environ, TODO_FILE=self.path)
        subprocess.run([sys.executable, "-m", "todo", "add", "z"], env=env, check=True, capture_output=True)
        r = subprocess.run([sys.executable, "-m", "todo", "stats"], env=env, capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "total: 1, done: 0, pending: 1")

    def test_old_still_work(self):
        self.fill()
        _, lines = self.cli("list", "--all")
        self.assertEqual(len(lines), 3)
