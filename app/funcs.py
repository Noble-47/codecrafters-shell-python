import os
import subprocess
from functools import partial

from .utils import search_path

BUILTINS = ["exit", "echo", "type", "pwd"]


def echo(args: list[str]) -> None:
    print(" ".join(args))


def pwd():
    print(os.getcwd())


def type_fn(args: list[str]) -> None:
    for arg in args:
        if arg in BUILTINS:
            print(f"{arg} is a shell builtin")
            continue
        path = search_path(arg)
        if path:
            print(f"{arg} is {path}")
        else:
            print(f"{arg}: not found")


def execute_if_executable(command: str, args: list[str] | None = None) -> None:
    exec_path = search_path(command)
    if args is None:
        args = []
    if exec_path:
        args.insert(0, command)
        subprocess.run(args, check=True)
    else:
        print(f"{command}: command not found")


class CommandDict(dict):

    def get(self, command):
        value = super().get(command)
        if value is None:
            return partial(execute_if_executable, command)
        return value


COMMANDS: dict[str, callable] = CommandDict({"echo": echo, "type": type_fn, "pwd": pwd})
