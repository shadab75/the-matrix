import sys

from qscore import rank, score

BOARD = {
    "sara": [{"accepted": True, "minute": 30, "wrong_attempts": 1}, {"accepted": True, "minute": 75, "wrong_attempts": 0}],
    "omid": [{"accepted": True, "minute": 20, "wrong_attempts": 0}, {"accepted": False, "minute": 0, "wrong_attempts": 3}],
    "nima": [{"accepted": True, "minute": 10, "wrong_attempts": 0}, {"accepted": True, "minute": 90, "wrong_attempts": 2}],
}


def test_score_adds_penalty_for_wrong_attempts():
    assert score(BOARD["sara"]) == (2, 125)


def test_rank_puts_more_solved_first_then_less_penalty():
    assert rank(BOARD) == ["sara", "nima", "omid"]


def test_board_round_trip(backend):
    backend.save(BOARD)
    assert backend.load() == BOARD


def test_known_issue_on_python_315():
    # Known issue #482: tie-breaking on 3.15 release candidates is still being investigated.
    assert sys.version_info < (3, 15), "known issue #482: not supported on Python 3.15 yet"
