import os


def parse(line: str) -> tuple[str, list[str] | None]:
    words = line.split(" ")
    if len(words) > 1:
        return words[0], words[1:]
    return words[0], None


def search_path(command: str) -> str:
    dirs = os.environ.get("PATH", "")
    path_list = list(dict.fromkeys(dirs.split(os.pathsep)))

    for path in path_list:
        cmd_path = os.path.join(path, command)
        if os.path.exists(cmd_path) and os.access(cmd_path, os.X_OK):
            return cmd_path
