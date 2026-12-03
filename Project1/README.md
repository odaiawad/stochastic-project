
# Problem and Model

## Following the Puzzle Trail: Analyzing Team Activities in an Educational Escape Room

### 1. The Idea Behind the Project

Imagine two students working together to solve a series of programming puzzles in an educational Escape Room.

Their journey is full of challenges. They move from one puzzle to another, sometimes getting help through hints and sometimes failing to obtain them.

But how do teams move between these activities? What are the most common paths they follow?

In this project, we use a **Discrete-Time Markov Chain (DTMC)** to study real team activities and understand how their progress changes over time.

### 2. Dataset Description

We use a real educational Escape Room dataset published on Zenodo.

Our main file is `seq_all.csv`, which records team activities during the challenge.

- Each row represents a team.
- Each column represents one minute of gameplay.
- Each value describes the team's activity.
- The recorded timeline covers up to 106 minutes.

**Dataset:** https://zenodo.org/records/14627346

**DOI:** `10.5281/zenodo.14627346`

### 3. Definition of States

We represent the teams' activities using seven states taken from the dataset:

| State | Activity | Description |
|---|---|---|
| S1 | Puzzle solving 1 | Working on the first puzzle. |
| S2 | Puzzle solving 2 | Working on the second puzzle. |
| S3 | Puzzle solving 3 | Working on the third puzzle. |
| S4 | Puzzle solving 4 | Working on the fourth puzzle. |
| S5 | Puzzle solving 5 | Working on the fifth puzzle. |
| S6 | Hint obtained | Successfully obtaining a hint. |
| S7 | Hint failed to obtain | Failing the attempt to obtain a hint. |

### 4. State Classification and R5 Target

The seven states represent activities that teams may move between during the challenge. We will examine the original transition matrix in R2 to identify whether any natural absorbing states exist.

For R5, if no natural absorbing states are found, we will select:

**S5 — Puzzle solving 5**

as our target state and temporarily treat it as an absorbing state in a separate matrix.

This allows us to calculate the probability and expected number of minutes required to reach the fifth puzzle for the first time.

This is only a mathematical modification for R5; the original dataset and transition matrix remain unchanged.

### 5. How the Model Works

Each team has its own activity sequence.

For example:

**Puzzle 1 → Hint obtained → Puzzle 1 → Puzzle 2 → Puzzle 3**

We examine consecutive activities to count how often one activity follows another.

These counts are converted into probabilities to build our Transition Matrix.

### 6. Modeling Assumptions and Markov Property

Our model is based on the following assumptions:

1. Each team is treated as an independent process.
2. Each time step represents one minute.
3. Missing observations are not treated as states or connected across gaps.
4. Transition probabilities are calculated from the recorded activities.
5. The current activity is assumed to provide enough information to estimate the next activity.

The Markov Property is a reasonable simplifying assumption because we use the team's current activity to estimate what happens next, without requiring the complete history of previous activities.

For example, when a team is working on Puzzle 2, the model uses the same transition probabilities from Puzzle 2, regardless of how the team arrived there.

### 7. Project Objectives

Through this model, we aim to discover:

- **Activity Patterns:** Which activities commonly follow one another?
- **Puzzle Progression:** How do teams move between the five puzzles?
- **Hint Usage:** What happens after successful and unsuccessful hint attempts?
- **n-Step Behavior:** How does the team's activity distribution change over time?
- **Long-Run Behavior:** What happens after many transitions?
- **Expected Steps:** How long does it take to reach Puzzle 5 for the first time?

Ultimately, our project turns real Escape Room activity records into a mathematical model that helps us understand how teams progress through challenges and use hints.
