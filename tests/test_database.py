from fuzzy_viewer.database.connection import get_connection
import sqlite3


def test_database_connection():
    connection = get_connection()

    assert isinstance(connection, sqlite3.Connection)
