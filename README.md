# Reinforcement Learning: Tic Tac Toe

This project applies **Reinforcement Learning (RL)** to train an agent that plays **Tic Tac Toe** by learning from experience. It features both a **Python-based RL implementation** and a **web-based environment** (HTML, CSS, JavaScript) for interaction.  

---

## Running it

Run everything from this folder (`tic-tac-toe/`) after installing the repository's `requirements.txt`.

**Play in the browser.** Start the backend, then open `index.html` in a browser:
```sh
python app.py
```
The page sends moves to `http://127.0.0.1:5000`; the agent loads its trained values from `policy_first.bin` and `policy_second.bin`.

**Play in the console:**
```sh
python tic_tac_toe.py
```
Use the following keys to place `X` or `O`:  
```
q | w | e  
---------
a | s | d  
---------
z | x | c  
```
For example, pressing `q` places a move in the **top-left** corner, and `d` places a move in the **center-right** position.  

---

## How the AI Learns

- **Self-Play Training**: The agent improves by playing against itself.  
- **State-Value Learning**: Assigns values to board positions based on past results.  
- **Separate policies**: the first and second player each learn their own value table (`policy_first.bin`, `policy_second.bin`).  
- **Judging System**: `judge.py` evaluates game outcomes for training.

## Training
Training is self-play between two agents with ε = 0.01. It is commented out in the `__main__` block of `tic_tac_toe.py`; uncomment `train(epochs=int(1e5))` to retrain. It overwrites the two policy files and plots both agents' win rates.
