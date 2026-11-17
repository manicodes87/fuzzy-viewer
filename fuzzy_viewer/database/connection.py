import sqlite3
from fuzzy_viewer.config.manager import get_config_folder


def get_connection():
    CONNECTION_STRING = get_config_folder() / "index.db"

    connection = sqlite3.connect(CONNECTION_STRING)

    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    connection.execute("PRAGMA synchronous = NORMAL")

    return connection


get_connection()
