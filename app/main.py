import sys


def parse(line: str) -> tuple[str, list[str] | None]:
    words = line.split(" ")
    if len(words) > 1:
        return words[0], words[1:]
    return words[0], None


def echo(args: list[str]) -> None:
    print(" ".join(args))


def main():
    while True:
        sys.stdout.write("$ ")
        command, args = parse(input())
        match command:
            case "exit":
                break
            case "echo":
                echo(args)
            case _:
                print(f"{command}: command not found")


if __name__ == "__main__":
    main()
