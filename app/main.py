import sys

from . import funcs
from .utils import parse


def main():
    while True:
        sys.stdout.write("$ ")
        command, args = parse(input())
        command_func = funcs.COMMANDS.get(command)
        if command == "exit":
            break
        else:
            command_func(args)


if __name__ == "__main__":
    main()
