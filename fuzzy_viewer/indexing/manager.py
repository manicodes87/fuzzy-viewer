from pathlib import Path
from multiprocessing import Process

from fuzzy_viewer.indexing.scanners.factory import create_scanner
from fuzzy_viewer.config.manager import ConfigManager
from fuzzy_viewer.indexing.workers.scanner_worker import ScannerWorker
from fuzzy_viewer.indexing.scanners.base import BaseScanner


class IndexingManager:
    def __init__(self, root: Path):
        self.root = root

        self.scanner: BaseScanner = None
        self.scanner_worker: ScannerWorker = None
        self.database_worker = None

    def choose_scanner(self, scanMethod) -> None:
        self.scanner = create_scanner(scanMethod)

    # Indexing proccess controllers
    def start(self):
        scanner_exceptions = self.scanner.getIndexingExceptions(
            ConfigManager.instance.get_indexing_dir()
        )

        self.scanner_worker = ScannerWorker(self.scanner, scanner_exceptions, 4)
        self.scanner_worker.scan(self.root)

    def pause(self):
        pass

    def resume(self):
        pass

    def stop(self):
        pass

    # Indexing proccess utils
    def get_progress(self):
        pass

    def get_status(self):
        pass
