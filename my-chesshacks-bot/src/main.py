from __future__ import annotations

import random
from typing import List

from chess import Move

from .utils import GameContext, chess_manager



rng = random.Random()

board = chess.Board()

# Wrap it in a DummyContext
ctx = DummyContext(board)

# Call your bot
move = random_bot(ctx)

def _get_legal_moves(ctx: GameContext) -> List[Move]:
    """Return a cached list of the current legal moves."""
    return list(ctx.board.generate_legal_moves())


@chess_manager.entrypoint
def random_bot(ctx: GameContext) -> Move:
    """Pick a random legal move and report uniform probabilities."""
    legal_moves = _get_legal_moves(ctx)
    if not legal_moves:
        ctx.logProbabilities({})
        raise ValueError("Position has no legal moves.")

    uniform_prob = 1.0 / len(legal_moves)
    ctx.logProbabilities({move: uniform_prob for move in legal_moves})
    return rng.choice(legal_moves)


@chess_manager.reset
def reset_bot(ctx: GameContext) -> None:
    """Nothing to reset for the random bot, but hook required by API."""
    pass
