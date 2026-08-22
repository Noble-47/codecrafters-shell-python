import os
import shlex


def parse(line: str) -> tuple[str, list[str] | None]:
    args = shlex.split(line, posix=True)
    command = args.pop(0)
    if not args:
        return command, None
    return command, args


def search_path(command: str) -> str:
    dirs = os.environ.get("PATH", "")
    path_list = list(dict.fromkeys(dirs.split(os.pathsep)))

    for path in path_list:
        cmd_path = os.path.join(path, command)
        if os.path.exists(cmd_path) and os.access(cmd_path, os.X_OK):
            return cmd_path
