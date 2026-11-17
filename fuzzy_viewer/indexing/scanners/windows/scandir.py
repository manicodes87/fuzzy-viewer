from indexing.scanners.base import BaseScanner

from pathlib import Path
from collections.abc import Iterator

from indexing.models import FileMetadata, ScanConfig


class WindowsScandirScanner(BaseScanner):
    def scan(self, root: Path, config: ScanConfig) -> Iterator[FileMetadata]:
        pass
