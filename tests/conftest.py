import os

import pytest

from qscore import open_backend


def pytest_terminal_summary(terminalreporter):
    terminalreporter.write_line("qscore backend: " + os.environ.get("QSCORE_BACKEND", "json"))


@pytest.fixture
def backend(tmp_path):
    return open_backend(directory=str(tmp_path))
