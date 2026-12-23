"""Contest scoring: accepted problems first, then less penalty time."""


def score(results: list[dict]) -> tuple[int, int]:
    """(solved, penalty minutes) for one contestant. Each wrong attempt before acceptance costs 20 minutes."""
    solved = penalty = 0
    for r in results:
        if r["accepted"]:
            solved += 1
            penalty += r["minute"] + 20 * r["wrong_attempts"]
    return solved, penalty


def rank(board: dict[str, list[dict]]) -> list[str]:
    return sorted(board, key=lambda name: (-score(board[name])[0], score(board[name])[1], name))
