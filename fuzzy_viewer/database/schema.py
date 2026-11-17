SCHEMA = """

CREATE TABLE IF NOT EXISTS roots (
    id INTEGER PRIMARY KEY,
    path TEXT NOT NULL UNIQUE,
    enabled INTEGER NOT NULL DEFAULT 1,
    last_scan REAL,
    scan_complete INTEGER NOT NULL DEFAULT 0,
    created_at REAL NOT NULL DEFAULT (unixepoch())
);

CREATE TABLE IF NOT EXISTS files (
    id INTEGER PRIMARY KEY,

    root_id INTEGER NOT NULL,
    parent_id INTEGER,

    path TEXT NOT NULL,
    name TEXT NOT NULL,
    extension TEXT,

    size INTEGER NOT NULL DEFAULT 0,
    mtime_ns INTEGER,
    is_directory INTEGER NOT NULL DEFAULT 0,

    -- Optional filesystem identity, useful for NTFS later.
    file_id TEXT,
    volume_id TEXT,

    FOREIGN KEY(root_id)
        REFERENCES roots(id)
        ON DELETE CASCADE,

    FOREIGN KEY(parent_id)
        REFERENCES files(id)
        ON DELETE CASCADE,

    UNIQUE(root_id, path)
);

CREATE INDEX IF NOT EXISTS idx_files_name
ON files(name);

CREATE INDEX IF NOT EXISTS idx_files_extension
ON files(extension);

CREATE INDEX IF NOT EXISTS idx_files_parent
ON files(parent_id);

CREATE INDEX IF NOT EXISTS idx_files_root
ON files(root_id);

CREATE INDEX IF NOT EXISTS idx_files_mtime
ON files(mtime_ns);
 
CREATE TABLE IF NOT EXISTS metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

"""
