import inspect
import os
import subprocess
from collections.abc import Callable
from functools import partial, wraps
from typing import get_origin

from .utils import search_path


class CommandDict(dict):

    def execute_if_executable(self, command: str, args: list[str] | None = None) -> None:
        exec_path = search_path(command)
        if args is None:
            args = []
        if exec_path:
            args.insert(0, command)
            subprocess.run(args, check=True)
        else:
            print(f"{command}: command not found")

    def get(self, command):
        value = super().get(command)
        if value is None:
            return partial(self.execute_if_executable, command)
        return value


BUILTINS = []  # ["exit", "echo", "type", "pwd", "cd"]
COMMANDS: dict[str, callable] = CommandDict()

# CommandDict({"echo": echo, "type": type_fn, "pwd": pwd, "cd": chdir})


def command(name: str) -> Callable:
    BUILTINS.append(name)
    cmd_name = name

    def decorator(func: Callable):

        COMMANDS[cmd_name] = func

        is_multi_value = False
        sig = inspect.signature(func)
        for param in sig.parameters.values():
            # only expecting functions with one input
            if get_origin(param.annotation) is list:
                is_multi_value = True
            break

        @wraps(func)
        def wrapper(args: list | None = None):
            if args is None:
                return func()
            if is_multi_value:
                return func(args)
            return func(args[0])

        return wrapper

    return decorator


@command("echo")
def echo(args: list[str]) -> None:
    print(" ".join(args))


@command("pwd")
def pwd():
    print(os.getcwd())


@command("type")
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


@command("cd")
def chdir(path: str) -> None:
    expanded_path = os.path.expanduser(path)
    try:
        os.chdir(expanded_path)
    except FileNotFoundError:
        print(f"cd: {path}: No such file or directory.")
    except NotADirectoryError:
        print(f"cd: not a directory: {path}")
