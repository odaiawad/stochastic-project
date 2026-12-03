
# R1 — Problem and Model

## Analyzing Team Activities in an Educational Escape Room

### 1. Problem Description

Imagine two students working together to escape an educational challenge by solving a series of programming puzzles.

Their progress is not always straightforward. They may move between puzzles, successfully obtain a hint, or fail when attempting to get one.

**But what determines their next activity?**

In this project, we use a **Discrete-Time Markov Chain (DTMC)** to analyze how teams move between different activities over time.

Our goal is to discover common activity patterns, understand hint usage, and estimate the probabilities of reaching important stages in the challenge.

### 2. Dataset Description

We use a real-world dataset published on Zenodo:

**Puzzle-solving Trace Log Data in a Pair-Programming Digital Educational Escape Room.**

The main file is `seq_all.csv`, which records the activities of participating teams over time.

- Each row represents a team.
- Each time column represents one minute of gameplay.
- Each recorded value describes the team's activity during that minute.
- The recorded timeline contains up to 106 minutes.

**Dataset Source:** https://zenodo.org/records/14627346

**DOI:** `10.5281/zenodo.14627346`

### 3. Definition of States

We represent the team's activities using seven states extracted from the dataset:

| State | Name | Description |
|---|---|---|
| S1 | Puzzle solving 1 | Working on the first puzzle. |
| S2 | Puzzle solving 2 | Working on the second puzzle. |
| S3 | Puzzle solving 3 | Working on the third puzzle. |
| S4 | Puzzle solving 4 | Working on the fourth puzzle. |
| S5 | Puzzle solving 5 | Working on the fifth puzzle. |
| S6 | Hint obtained | Successfully obtaining a hint. |
| S7 | Hint failed to obtain | Attempting to obtain a hint but failing. |

### 4. State Classification

In the original model, all seven states represent activities that teams may move between.

we select two target states:

- **S5 — Puzzle solving 5:** Reaching the fifth puzzle for the first time.
- **S7 — Hint failed to obtain:** Experiencing an unsuccessful hint attempt for the first time.

These two states will be temporarily treated as absorbing states in a separate version of the transition matrix, allowing us to compare which event is reached first.

This modification is only for R5 analysis and does not change the original dataset or transition matrix.

### 5. How the Model Works

Each team has a sequence of activities recorded over time.

For example:

Puzzle solving 1 → Hint obtained → Puzzle solving 1 → Puzzle solving 2 → Puzzle solving 3.

We examine consecutive activities to count how often teams move from one state to another.

These observed transitions are then converted into probabilities to construct the Markov Transition Matrix.

### 6. Modeling Assumptions and Markov Property

Our model uses the following assumptions:

1. Each team is treated as a separate process.
2. Each time step represents one minute.
3. Missing observations are not treated as states or connected across gaps.
4. Transition probabilities are estimated from the observed activity sequences.
5. The current activity is assumed to provide sufficient information to estimate the next activity.

The Markov Property is a reasonable simplifying assumption because each recorded activity represents the team's current situation. Therefore, the model estimates the next activity based on the current state rather than the complete history of previous activities.

### 7. Project Objectives

Through this model, we aim to answer:

- **Activity Transitions:** Which activities are most likely to follow one another?
- **Puzzle Progression:** How do teams move between the five puzzles?
- **Hint Analysis:** How do successful and unsuccessful hint attempts affect activity transitions?
- **Long-Run Behavior:** How does the activity distribution change over time?
- **First-Hit Analysis:** Is the team more likely to reach Puzzle 5 or fail to obtain a hint first?
- **Expected Steps:** How long does it take to reach one of these target states?

Ultimately, this project transforms real educational Escape Room activity records into a mathematical model for understanding and analyzing team behavior.
