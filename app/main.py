import sys

from .utils import parse
from . import funcs


def main():
    while True:
        sys.stdout.write("$ ")
        command, args = parse(input())
        command_func = funcs.COMMANDS.get(command, None)
        if command == "exit":
            break
        elif command_func is None:
            print(f"{command}: command not found")
        else:
            if args:
                command_func(args)
            else:
                command_func()


if __name__ == "__main__":
    main()
