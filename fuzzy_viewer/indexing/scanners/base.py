from abc import ABC, abstractmethod
from queue import Queue
from collections.abc import Iterator
from pathlib import Path

from fuzzy_viewer.indexing.models import FileMetadata, ScanConfig


class BaseScanner(ABC):

    @abstractmethod
    def scan(self, task_queue: Queue, config: list[str]) -> Iterator[FileMetadata]:
        pass

    @abstractmethod
    def getIndexingExceptions(self, config_path: Path) -> list[str]:
        pass
