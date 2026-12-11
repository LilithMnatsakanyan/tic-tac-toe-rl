# Tic-tac-toe agent trained by self-play
A reinforcement-learning agent that learns tic-tac-toe only by playing against itself, with a browser game to play against it.

<img src="images/web_demo.jpg" width="360" alt="The web game in the middle of a match: the agent (O) has taken a corner and blocked X"/>

## Problem
Learn to play tic-tac-toe well with no rules of strategy given: the agent only knows which moves are legal and who won at the end of a game. This is the introductory example of chapter 1 of Sutton & Barto, *Reinforcement Learning: An Introduction*, extended here with a web interface.

## Approach
- **State values.** Each player keeps a table with a value for every reachable board position (5,478 positions), initialized to 1 for a win, 0 for a loss, and 0.5 for a tie or an unfinished game.
- **Temporal-difference learning.** After each game, the values of the positions the player went through are updated backwards: `V(S_t) ← V(S_t) + α [V(S_t+1) − V(S_t)]`, with step size α = 0.1. Only greedy moves are learned from.
- **Self-play.** Two agents play against each other, each choosing the move to the highest-valued next position, and a random move with probability ε = 0.01.
- **Two policies.** The first and second player learn separate tables, saved as `policy_first.bin` and `policy_second.bin`.
- **Web game.** A Flask backend (`app.py`) loads the trained tables and answers moves from the browser page (`index.html`, `script.js`, `style.css`), with sounds for win, loss and tie.

## Results
1,000 games per match-up with the trained agent playing greedily (`python evaluate.py`):

| Match-up | Agent wins | Ties | Agent losses |
|---|---|---|---|
| Agent vs agent | – | 1,000 | – |
| Agent (moves first) vs random player | 991 | 9 | 0 |
| Agent (moves second) vs random player | 906 | 87 | 7 |

Two trained agents always draw, which is the result of perfect play in tic-tac-toe. Against a random opponent the agent never loses when it moves first; moving second it loses 7 games in 1,000.

## Running it
```bash
pip install -r requirements.txt
```

**Play in the browser.** Start the backend, then open `index.html` in a browser and choose X or O:
```bash
python app.py
```
The page sends moves to `http://127.0.0.1:5000`.

**Play in the console:**
```bash
python tic_tac_toe.py
```
Place your mark with the keys

```
q | w | e
---------
a | s | d
---------
z | x | c
```

**Evaluate the agent:** `python evaluate.py`

**Retrain:** uncomment `train(epochs=int(1e5))` in the `__main__` block of `tic_tac_toe.py`. Training overwrites the two policy files and plots both agents' win rates during self-play.

## Files
| File | Contents |
|---|---|
| `state.py` | Board, win/tie check, enumeration of all reachable positions |
| `player.py` | `RLPlayer` (value table, ε-greedy moves, TD update) and `HumanPlayer` (console) |
| `judge.py` | Runs a game between two players |
| `tic_tac_toe.py` | Training, agent-vs-agent competition, console game |
| `app.py` | Flask backend for the web game |
| `evaluate.py` | Win/tie/loss counts against itself and a random player |

## Next steps
- Exploit board symmetry (rotations and reflections) to cut the value table about eightfold and speed up training.
- Train against a mix of self-play and random opponents, to remove the remaining losses when moving second.
- Deploy the web game so it can be played without installing anything.

This project is also part of my [Sutton & Barto implementations](https://github.com/LilithMnatsakanyan/reinforcement-learning-sutton-barto).
