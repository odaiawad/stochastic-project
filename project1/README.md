
# R1 — Problem and Model
## The Escape Room Challenge

### 1. The Story Behind the Model

Imagine entering a mysterious room with one goal: find your way out.

The door is locked, clues are hidden throughout the room, and several puzzles stand between you and freedom. Every decision matters. You might discover a useful clue, successfully solve a puzzle, get stuck, or eventually decide to give up.

But what are the chances of escaping?

How does the player's current progress influence the possible outcome of the game?

To explore these questions, we model the Escape Room experience as a **Discrete-Time Markov Chain (DTMC)**. Instead of following every movement of the player, we represent the journey through a set of meaningful stages and study how the player moves between them over time.

Our goal is to understand the possible paths through the game, estimate the chances of success or failure, and determine how long the experience is expected to last.

### 2. Defining the Player's Journey

We divide the game into five states. Each state represents a different situation in the player's journey.

| State | Name | What It Represents |
|---|---|---|
| S1 | Searching | The player explores the room, looking for hidden clues, keys, or useful objects. |
| S2 | Solving | The player has found useful information and is attempting to solve a puzzle. |
| S3 | Stuck | The player is struggling to make progress and cannot solve the current challenge. |
| S4 | Escaped | The player has successfully solved the challenges and unlocked the exit. |
| S5 | Gave Up | The player decides to stop trying, bringing the game to an end. |

### 3. Understanding the Two Possible Endings

The player's journey can end in one of two ways:

**Successful Ending — Escaped (S4)**

The player solves the challenges, unlocks the door, and leaves the room. This is a successful absorbing state because the game is considered completed once the player escapes.

**Unsuccessful Ending — Gave Up (S5)**

The challenges become too difficult, and the player decides to stop. This is also an absorbing state because the game ends once the player gives up.

The other three states — Searching, Solving, and Stuck — are transient states, as the player can move between them before reaching a final outcome.

### 4. How the Model Represents the Game

The game is not necessarily a straight path. A player may search for clues more than once, move between solving and getting stuck, or return to an earlier stage before making progress.

Our model captures these different possibilities through transition probabilities.

For example:
- A player in Searching may discover a clue and move to Solving.
- A player in Solving may struggle and move to Stuck.
- A player in Stuck may recover, return to Searching, or decide to give up.
- A player may eventually reach Escaped and successfully complete the game.

This structure allows us to study different possible journeys without having to simulate every individual action.

### 5. Modeling Assumptions

To keep the model manageable and mathematically consistent, we make the following assumptions:

1. Every step represents one meaningful decision or stage transition in the game.
2. The player starts in the Searching state.
3. The game rules and difficulty remain unchanged throughout the process.
4. The player's current state is treated as a sufficient summary of their progress when estimating the next transition.
5. Once the player reaches Escaped or Gave Up, the game is considered finished, and no further transitions occur.

These assumptions simplify the game into a finite-state model that can be analyzed mathematically.

### 6. Why We Chose a Markov Chain

A Markov Chain is a suitable choice for this project because the Escape Room game can be represented through a finite set of clearly defined states with possible transitions between them.

More importantly, the current stage of the player's journey provides the information needed by our simplified model to describe the next possible stage.

This allows us to analyze the player's progress using a transition matrix and answer practical questions about the game's outcomes.

### 7. What We Want to Discover

Through this model, we aim to investigate:

- **Escape Probability:** What is the probability that the player eventually escapes?
- **Failure Probability:** How likely is the player to give up?
- **Expected Game Duration:** How many steps are expected before the game ends?
- **Long-Term Behavior:** What happens to the player's state after many transitions?
- **Starting Position:** How does beginning in a different state affect the final outcome?

Ultimately, this project transforms a simple Escape Room scenario into a mathematical model that helps us understand and analyze the different possible outcomes of the player's journey.
