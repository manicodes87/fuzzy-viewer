import platform

from indexing.scanners.base import BaseScanner
from indexing.scanners.windows.scandir import WindowsScandirScanner
from indexing.scanners.windows.mft import WindowsMFTScanner
from indexing.models import ScannerMethods


def create_scanner(method: ScannerMethods) -> BaseScanner:

    system = platform.system()

    if system == "Windows":
        if method == ScannerMethods.MFT or method == ScannerMethods.AUTO:
            return WindowsMFTScanner()

        return WindowsScandirScanner()

    raise NotImplementedError(f"No scanner available for {system}")
