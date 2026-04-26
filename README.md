# Tic Tac Toe AI with Minimax and Alpha-Beta Pruning

This project implements an intelligent Tic Tac Toe agent using the Minimax algorithm enhanced with Alpha-Beta pruning. The AI plays optimally and can never lose.

---

## Features

* Minimax algorithm implementation
* Alpha-Beta pruning for performance optimization
* Two-agent simulation (AI vs AI)
* Move-by-move board visualization
* Utility-based decision making
* Step-by-step evaluation tracing

---

## How It Works

The game is solved using adversarial search:

* The maximizing player (X) tries to maximize the score
* The minimizing player (O) tries to minimize the score
* Terminal states are assigned utilities:

  * Win: +10 or -10 (adjusted by depth)
  * Draw: 0

Alpha-Beta pruning reduces unnecessary computations by cutting off branches that cannot affect the final decision.

---

## Game Flow

* X and O alternate turns
* Each move is chosen using Minimax search
* The AI evaluates all possible outcomes recursively
* The game ends when:

  * A player wins, or
  * The board is full

---

## Output

* Board state after every move
* AI decision process (evaluated moves and utilities)
* Alpha-Beta pruning logs
* Final result (Win or Draw)

---

## Tech Stack

* Python 3
* Standard library (math only)

## Concepts Used

* Adversarial Search
* Minimax Algorithm
* Alpha-Beta Pruning
* Game Theory
* Recursive Tree Search

---

## Notes

* The AI plays optimally; it will never lose.
* Alpha-Beta pruning significantly reduces the number of evaluated nodes.
* The game demonstrates decision-making in zero-sum environments.
