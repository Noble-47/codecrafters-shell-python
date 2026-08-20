from .utils import search_path

BUILTINS = ["exit", "echo", "type"]


def echo(args: list[str]) -> None:
    print(" ".join(args))


def type_fn(args: list[str]) -> None:
    for arg in args:
        if arg in BUILTINS:
            print(f"{arg} is a shell builtin")
        elif:
            path = search_path(arg):
            if path:
                print(f"{arg} : is {path}")
        else:
            print(f"{arg}: not found")


COMMANDS = {
    "echo": echo,
    "type": type_fn,
}
