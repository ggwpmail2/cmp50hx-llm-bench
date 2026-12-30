import argparse

from .commands import REGISTRY
from .store import Store


def build_parser():
    p = argparse.ArgumentParser(prog="todo")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name, cls in REGISTRY.items():
        sp = sub.add_parser(name, help=cls.help)
        cls.configure(sp)
    return p


def main(argv=None, out=print, store=None):
    args = build_parser().parse_args(argv)
    cmd = REGISTRY[args.cmd](store or Store(), out)
    return cmd.run(args)
