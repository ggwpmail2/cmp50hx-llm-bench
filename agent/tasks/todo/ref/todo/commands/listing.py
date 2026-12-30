from . import command
from .base import Command
from ..fmt import line


@command("list", "показать задачи")
class List(Command):
    @staticmethod
    def configure(parser):
        parser.add_argument("--all", action="store_true")
        parser.add_argument("--tag")

    def run(self, args):
        for item in self.store.load():
            if item["done"] and not args.all:
                continue
            if args.tag and args.tag not in item.get("tags", []):
                continue
            self.out(line(item))
        return 0
