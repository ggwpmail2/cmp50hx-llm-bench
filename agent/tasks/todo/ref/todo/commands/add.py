from . import command
from .base import Command


@command("add", "добавить задачу")
class Add(Command):
    @staticmethod
    def configure(parser):
        parser.add_argument("text")
        parser.add_argument("--tag", action="append", default=[])

    def run(self, args):
        items = self.store.load()
        item = {"id": self.store.next_id(items), "text": args.text, "done": False, "tags": args.tag}
        items.append(item)
        self.store.save(items)
        self.out(f"added {item['id']}")
        return 0
