import sqlite3
from pathlib import Path
from flask import current_app, g


def database():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"], timeout=10)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys=ON")
    return g.db


def close_database(error=None):
    if "db" in g:
        g.pop("db").close()


def migrate():
    db = database()
    db.execute("CREATE TABLE IF NOT EXISTS migrations(name TEXT PRIMARY KEY)")
    for path in sorted(Path(__file__).with_name("migrations").glob("*.sql")):
        with db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT 1 FROM migrations WHERE name=?", (path.name,)).fetchone():
                continue
            for statement in path.read_text(encoding="utf-8").split(";"):
                if statement.strip():
                    db.execute(statement)
            db.execute("INSERT INTO migrations VALUES (?)", (path.name,))
