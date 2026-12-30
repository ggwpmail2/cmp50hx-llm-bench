import json

from . import command
from .base import Command


@command("stats", "статистика")
class Stats(Command):
    @staticmethod
    def configure(parser):
        parser.add_argument("--json", action="store_true")
        parser.add_argument("--tag")

    def run(self, args):
        items = [i for i in self.store.load() if not args.tag or args.tag in i.get("tags", [])]
        done = sum(1 for i in items if i["done"])
        s = {"total": len(items), "done": done, "pending": len(items) - done}
        self.out(json.dumps(s) if args.json else f"total: {s['total']}, done: {s['done']}, pending: {s['pending']}")
        return 0
