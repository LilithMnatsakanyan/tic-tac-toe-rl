"""Play the trained agent against itself and against a uniformly random player.

Run from this folder: python evaluate.py
"""
import numpy as np

from judge import Judge
from player import RLPlayer
from state import get_all_states

GAMES = 1000
rng = np.random.default_rng(0)


class RandomPlayer:
    """Picks a random empty cell; same interface as HumanPlayer."""

    def __init__(self):
        self.symbol = None
        self.state = None

    def reset(self):
        pass

    def set_state(self, state):
        self.state = state

    def set_symbol(self, symbol):
        self.symbol = symbol

    def act(self, rows=3, columns=3):
        free = np.argwhere(self.state.data == 0)
        i, j = free[rng.integers(len(free))]
        return int(i), int(j), self.symbol


def play_games(all_states, player1, player2):
    judge = Judge(player1, player2)
    for player in (player1, player2):
        if isinstance(player, RLPlayer):
            player.load_policy()
    results = {"X wins": 0, "O wins": 0, "ties": 0}
    for _ in range(GAMES):
        winner = judge.play(all_states)
        results["X wins" if winner == 1 else "O wins" if winner == -1 else "ties"] += 1
        judge.reset()
    return results


if __name__ == "__main__":
    all_states = get_all_states()
    agent = lambda: RLPlayer(all_states, epsilon=0)
    print("agent (X) vs agent (O): ", play_games(all_states, agent(), agent()))
    print("agent (X) vs random (O):", play_games(all_states, agent(), RandomPlayer()))
    print("random (X) vs agent (O):", play_games(all_states, RandomPlayer(), agent()))
