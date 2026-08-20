import os
from itertools import zip_longest
from pathlib import Path


def parse(line: str) -> tuple[str, list[str] | None]:
    words = line.split(" ")
    if len(words) > 1:
        return words[0], words[1:]
    return words[0], None


def search_path(command: str) -> str | Path:
    dirs = os.environ.get("PATH", "")
    path_list = list(dict.fromkeys(dirs.split(os.pathsep)))

    batches = zip_longest(*[os.scandir(path) for path in path_list if os.path.isdir(path)])

    for batch in batches:
        for f in filter(lambda x: x is not None, batch):
            if f.name == command and os.access(f.path, os.X_OK):
                return f.path
