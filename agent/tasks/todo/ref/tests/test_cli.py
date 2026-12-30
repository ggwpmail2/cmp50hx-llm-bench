import os
import tempfile
import unittest

from todo.cli import main
from todo.store import Store


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.tmp.close()
        os.unlink(self.tmp.name)
        self.store = Store(self.tmp.name)
        self.lines = []

    def run_cli(self, *argv):
        self.lines = []
        return main(list(argv), out=self.lines.append, store=self.store)

    def test_add_list_done(self):
        self.run_cli("add", "купить хлеб", "--tag", "дом")
        self.run_cli("add", "отчёт")
        self.run_cli("done", "1")
        self.run_cli("list")
        self.assertEqual(self.lines, ["[ ] 2: отчёт"])
