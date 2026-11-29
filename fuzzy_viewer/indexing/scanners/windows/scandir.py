from fuzzy_viewer.indexing.scanners.base import BaseScanner
from fuzzy_viewer.indexing.models import FileMetadata, ScanConfig
from fuzzy_viewer.indexing.scanners.windows.checks import checkWindowsConfig

from pathlib import Path
import os
import logging

from collections.abc import Iterator
from queue import Queue

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(threadName)s] %(message)s",
)


class WindowsScandirScanner(BaseScanner):
    def scan(self, task_queue: Queue, config: list[str]) -> Iterator[FileMetadata]:
        while True:
            current_dir = task_queue.get()
            try:
                if current_dir is None:
                    return

                with os.scandir(current_dir) as sub_dirs:
                    for sub_dir in sub_dirs:
                        try:
                            if sub_dir.is_symlink():
                                continue
                            if sub_dir.is_junction():
                                continue
                            if sub_dir.is_dir(follow_symlinks=False):
                                if sub_dir.name.lower() in config:
                                    continue

                                task_queue.put(Path(sub_dir.path))
                                continue

                            stat = sub_dir.stat(follow_symlinks=False)

                            yield {
                                "path": sub_dir.path,
                                "name": sub_dir.name,
                                "size": stat.st_size,
                                "modfified_at": stat.st_mtime,
                            }
                        except Exception:
                            continue
            except Exception:
                continue

            finally:
                task_queue.task_done()

    def getIndexingExceptions(self, config_path: Path):
        return checkWindowsConfig(config_path)
