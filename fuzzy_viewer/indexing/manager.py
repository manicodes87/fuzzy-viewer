from pathlib import Path
from indexing.scanners.factory import create_scanner


class IndexingManager:
    def __init__(self, root: Path):
        self.root = root

        self.scanner = None
        self.queue_manager = None
        self.scanner_worker = None
        self.database_worker = None

    def choose_scanner(self, scanMethod) -> None:
        self.scanner = create_scanner(scanMethod)

    # Indexing proccess controllers
    def start(self):
        self.scanner.scan()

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
