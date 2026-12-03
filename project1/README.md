# Project 1: Escape Room as a Markov Chain

## Team Members
| Name | ID |
|---|---|
| (name 1) | (id) |
| (name 2) | (id) |

## R1: Problem Description

This project models a player's behavior inside an Escape Room game using a
Markov chain. The player starts inside a locked room and must find clues,
solve puzzles, and unlock the exit. During the game, the player may either
escape successfully or give up.

The objective is to analyze the transitions between the player's states and to
calculate the probability of escaping, the probability of giving up, and the
expected number of steps until the game ends. Game designers can use such an
analysis to balance difficulty and reduce the number of players who quit.

Each step represents about five minutes of play. Every player starts in the
**Searching** state.

## States

| State | Description | Type |
|---|---|---|
| Searching | Looking for clues and keys | Transient |
| Solving | Attempting to solve puzzles | Transient |
| Stuck | Unable to make progress | Transient |
| Escaped | Successfully leaving the room | Absorbing |
| GaveUp | Giving up and ending the game | Absorbing |

## Markov Property

We assume that the probability of the player's next state depends only on the
current state. This is a reasonable approximation because each state describes
what the player is currently doing, and a player who is Stuck behaves similarly
regardless of how they reached that state. It is still an approximation: real
progress also depends on how many clues the player has already collected, which
the model does not track. We list this as a limitation.

## Project Files
- `escape_room.py`: builds P and computes R3, R4 and R5
- `data/`: transition matrix and results
- `figures/`: state-transition diagram and plots
- `report/`: written report

## How to Run
```
pip install numpy pandas matplotlib
python escape_room.py
```
