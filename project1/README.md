
## R1 — Problem and Model

### 1. Problem Description

Imagine entering a locked room where you must find clues, solve puzzles, and discover the way out.

During the game, the player may find useful clues, solve puzzles, get stuck, successfully escape, or give up.

In this project, we use a **Markov Chain** to model the player's journey and analyze the probability of escaping, the probability of giving up, and the expected number of steps until the game ends.

### 2. Definition of States

We represent the game using five states:

| State | Name | Description |
|---|---|---|
| S1 | Searching | Looking for clues and keys. |
| S2 | Solving | Trying to solve the puzzles. |
| S3 | Stuck | Unable to make progress. |
| S4 | Escaped | Successfully leaving the room. |
| S5 | Gave Up | Giving up and ending the game. |

**Transient States:** Searching, Solving, and Stuck.

**Absorbing States:** Escaped and Gave Up, because the game ends when either state is reached.

### 3. Markov Property

We assume that the player's next state depends only on their current state.

For example, if the player is currently Searching, the possible next states are determined by the Searching state, regardless of the previous stages.

This assumption is reasonable for our simplified game because each state represents the player's current progress, and the game rules remain unchanged.

### 4. Model Selection

We chose a **Discrete-Time Markov Chain (DTMC)** because the player's journey can be represented using a finite number of states and transitions between them.

The player's progress is directly represented by these states, so a regular Markov Chain is sufficient for this project.
