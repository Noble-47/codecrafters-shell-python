import sys

from . import funcs
from .utils import parse


def main():
    while True:
        sys.stdout.write("$ ")
        command, args = parse(input())
        command_func = funcs.COMMANDS.get(command, None)
        if command == "exit":
            break
        elif command_func is None:
            print(f"{command}: command not found")
        elif args:
            command_func(args)
        else:
            command_func()


if __name__ == "__main__":
    main()
