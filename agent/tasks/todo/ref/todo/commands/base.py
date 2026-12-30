class Command:
    name = ""
    help = ""

    def __init__(self, store, out):
        self.store = store
        self.out = out

    @staticmethod
    def configure(parser):
        pass

    def run(self, args):
        raise NotImplementedError
