import sys

from . import funcs


def parse(line: str) -> tuple[str, list[str] | None]:
    words = line.split(" ")
    if len(words) > 1:
        return words[0], words[1:]
    return words[0], None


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
