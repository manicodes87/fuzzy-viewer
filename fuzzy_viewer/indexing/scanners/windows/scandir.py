from fuzzy_viewer.indexing.scanners.base import BaseScanner
from fuzzy_viewer.indexing.models import FileMetadata, ScanConfig
from fuzzy_viewer.indexing.scanners.windows.checks import checkWindowsConfig

from pathlib import Path
import os

from collections.abc import Iterator


class WindowsScandirScanner(BaseScanner):
    def scan(self, root: Path, config: list[str]) -> Iterator[FileMetadata]:
        stack = [root]
        while stack:
            current_dir = stack.pop()
            try:
                with os.scandir(current_dir) as sub_dirs:
                    for sub_dir in sub_dirs:
                        try:
                            if sub_dir.is_symlink():
                                continue
                            if sub_dir.is_junction():
                                continue
                            if sub_dir.is_dir(follow_symlinks=False):
                                if sub_dir.name.casefold() in config:
                                    continue

                                stack.append(sub_dir)
                                continue

                            stat = sub_dir.stat(follow_symlinks=False)

                            yield {
                                "path": sub_dir.path,
                                "name": sub_dir.name,
                                "size": stat.st_size,
                                "modfified_at": stat.st_mtime,
                            }
                        except OSError:
                            continue
            except OSError:
                continue
