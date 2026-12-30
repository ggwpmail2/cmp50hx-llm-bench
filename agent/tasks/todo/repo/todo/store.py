import json
import os

DEFAULT_PATH = os.environ.get("TODO_FILE", os.path.expanduser("~/.todo.json"))


class Store:
    def __init__(self, path=None):
        self.path = path or os.environ.get("TODO_FILE") or DEFAULT_PATH

    def load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, encoding="utf-8") as f:
            return json.load(f)

    def save(self, items):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=1)

    def next_id(self, items):
        return max((i["id"] for i in items), default=0) + 1
