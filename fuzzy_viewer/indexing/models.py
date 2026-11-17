from dataclasses import dataclass, field
from enum import Enum, auto
from pathlib import Path
from datetime import datetime

# -------------------------
# Filesystem models
# -------------------------


@dataclass(slots=True)
class FileMetadata:
    path: Path
    name: str
    size: int
    modified_at: float
    is_directory: bool = False


# -------------------------
# Configuration
# -------------------------


@dataclass(slots=True)
class ScanConfig:
    root: Path

    excluded_names: set[str] = field(default_factory=set)
    excluded_paths: set[Path] = field(default_factory=set)

    follow_symlinks: bool = False
    follow_junctions: bool = False

    scan_hidden_files: bool = True
    scan_system_files: bool = False

    batch_size: int = 1000


# -------------------------
# Indexing lifecycle
# -------------------------


class IndexingStatus(Enum):
    IDLE = auto()
    STARTING = auto()
    RUNNING = auto()
    PAUSED = auto()
    RECONCILING = auto()
    STOPPING = auto()
    COMPLETED = auto()
    FAILED = auto()


# -------------------------
# Progress tracking
# -------------------------


@dataclass(slots=True)
class IndexingProgress:
    discovered: int = 0
    indexed: int = 0
    skipped: int = 0
    errors: int = 0

    current_directory: Path | None = None
    started_at: datetime | None = None
    finished_at: datetime | None = None


# -------------------------
# Filesystem changes
# -------------------------


class ChangeType(Enum):
    CREATED = auto()
    MODIFIED = auto()
    DELETED = auto()
    RENAMED = auto()


@dataclass(slots=True)
class FileChange:
    change_type: ChangeType
    path: Path
    old_path: Path | None = None


# -------------------------
# Scan results
# -------------------------


@dataclass(slots=True)
class ScanResult:
    discovered: int = 0
    skipped: int = 0
    errors: int = 0
    completed: bool = False


# -------------------------
# Scan Methods
# -------------------------


class ScannerMethods(Enum):
    AUTO = 0
    MFT = 1


# -------------------------
# Reconciliation results
# -------------------------


@dataclass(slots=True)
class ReconciliationResult:
    inserted: int = 0
    updated: int = 0
    deleted: int = 0
    unchanged: int = 0
    errors: int = 0
