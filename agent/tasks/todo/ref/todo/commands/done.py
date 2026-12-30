from . import command
from .base import Command


@command("done", "отметить выполненной")
class Done(Command):
    @staticmethod
    def configure(parser):
        parser.add_argument("id", type=int)

    def run(self, args):
        items = self.store.load()
        for item in items:
            if item["id"] == args.id:
                item["done"] = True
                self.store.save(items)
                self.out(f"done {args.id}")
                return 0
        self.out(f"no task {args.id}")
        return 1
