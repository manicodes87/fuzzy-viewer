from abc import ABC, abstractmethod
from pathlib import Path
from collections.abc import Iterator

from fuzzy_viewer.indexing.models import FileMetadata, ScanConfig


class BaseScanner(ABC):

    @abstractmethod
    def scan(self, root: Path, config: ScanConfig) -> Iterator[FileMetadata]:
        pass
