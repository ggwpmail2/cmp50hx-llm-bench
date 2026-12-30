REGISTRY = {}


def command(name, help_text):
    def deco(cls):
        cls.name = name
        cls.help = help_text
        REGISTRY[name] = cls
        return cls
    return deco


from . import add, listing, done, stats  # noqa: E402,F401
