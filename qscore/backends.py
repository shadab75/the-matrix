"""Where scoreboards are stored. QSCORE_BACKEND picks json or sqlite."""

import json
import os
import sqlite3
import sys
import tempfile


class JsonBackend:
    def __init__(self, path: str):
        self.path = path

    def save(self, board: dict) -> None:
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(board, fh)

    def load(self) -> dict:
        with open(self.path, encoding="utf-8") as fh:
            return json.load(fh)


class SqliteBackend:
    def __init__(self, path: str):
        if sys.version_info < (3, 13):
            raise RuntimeError("the sqlite backend needs Python 3.13 or newer")
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS board (name TEXT PRIMARY KEY, results TEXT)")

    def save(self, board: dict) -> None:
        with self.db:
            for name, results in board.items():
                self.db.execute("REPLACE INTO board VALUES (?, ?)", (name, json.dumps(results)))

    def load(self) -> dict:
        return {name: json.loads(results) for name, results in self.db.execute("SELECT name, results FROM board")}


def open_backend(kind: str | None = None, directory: str | None = None):
    kind = kind or os.environ.get("QSCORE_BACKEND", "json")
    directory = directory or tempfile.mkdtemp(prefix="qscore-")
    if kind == "json":
        return JsonBackend(os.path.join(directory, "board.json"))
    if kind == "sqlite":
        return SqliteBackend(os.path.join(directory, "board.db"))
    raise ValueError("unknown backend: " + kind)
