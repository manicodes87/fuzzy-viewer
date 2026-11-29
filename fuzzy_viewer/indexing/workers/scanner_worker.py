from queue import Queue
from pathlib import Path
import threading
import logging
from time import perf_counter

from fuzzy_viewer.indexing.scanners.base import BaseScanner

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(threadName)s] %(message)s",
)


class ScannerWorker:
    def __init__(self, scanner: BaseScanner, config: list[str], workers: int = 2):
        self.workers = workers
        self.task_queue = Queue()
        self.scanner = scanner
        self.config = config

    def _worker(self):
        try:
            for index, metadata in enumerate(
                self.scanner.scan(self.task_queue, self.config)
            ):
                # logging.info(metadata)
                pass

        except Exception:
            logging.exception("Scanner worker crashed")

    def scan(self, root: Path):

        start_time = perf_counter()

        threads = []

        for i in range(self.workers):
            thread = threading.Thread(target=self._worker, name=f"Scanner-{i}")
            thread.start()
            threads.append(thread)

        self.task_queue.put(root)

        self.task_queue.join()

        for _ in threads:
            self.task_queue.put(None)

        self.task_queue.join()

        for thread in threads:
            thread.join()

        elapsed = perf_counter() - start_time
        logging.info("Scan completed in %.3f seconds", elapsed)
