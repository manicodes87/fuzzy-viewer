import platform

from fuzzy_viewer.indexing.scanners.base import BaseScanner
from fuzzy_viewer.indexing.scanners.windows.scandir import WindowsScandirScanner

from fuzzy_viewer.indexing.scanners.windows.mft import WindowsMFTScanner
from fuzzy_viewer.indexing.models import ScannerMethods


def create_scanner(method: ScannerMethods) -> BaseScanner:

    system = platform.system()

    if system == "Windows":
        if method == ScannerMethods.MFT or method == ScannerMethods.AUTO:
            return WindowsMFTScanner()

        if method == ScannerMethods.IDFS:
            return WindowsScandirScanner()

        return WindowsScandirScanner()

    raise NotImplementedError(f"No scanner available for {system}")
