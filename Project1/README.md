# Problem and Model

## Analyzing Team Activities in an Educational Escape Room

### 1. The Story Behind the Model

Imagine a team of two students participating in an educational Escape Room challenge.

Their goal is to complete a series of programming puzzles by working together, discussing solutions, and using hints when needed.

During the activity, teams move between different puzzle-solving stages. Sometimes they continue working on the same puzzle, request a hint, successfully obtain one, or fail to obtain it.

But how do teams move between these activities?

Which activities are most likely to follow one another?

Does obtaining a hint change what the team does next?

To explore these questions, we use a **Discrete-Time Markov Chain (DTMC)** to model the progression of team activities over time.

Instead of relying on hypothetical probabilities, we use real activity sequences collected during an educational Escape Room experiment.

Our goal is to understand team behavior and identify the most common transitions between different activities.

### 2. Dataset Description

This project uses a publicly available dataset from Zenodo titled:

**"Puzzle-solving trace log data in a pair-programming digital educational escape room."**

The dataset accompanies a research study about student interactions, puzzle-solving behavior, and learning outcomes during an educational Escape Room activity.

The main dataset used in our model is `seq_all.csv`.

It contains:
- Each row represents one participating team.
- Each column represents one minute of the activity.
- The recorded activities describe what each team was doing during that minute.
- The recorded timeline contains up to 106 minutes.

The data allows us to follow each team's progress and identify transitions between consecutive activities.

**Dataset Source:** https://zenodo.org/records/14627346

**DOI:** 10.5281/zenodo.14627346

### 3. Definition of States

We represent the recorded team activities using seven states:

| State | Name | Description |
|---|---|---|
| S1 | Puzzle solving 1 | The team works on the first programming puzzle. |
| S2 | Puzzle solving 2 | The team works on the second programming puzzle. |
| S3 | Puzzle solving 3 | The team works on the third programming puzzle. |
| S4 | Puzzle solving 4 | The team works on the fourth programming puzzle. |
| S5 | Puzzle solving 5 | The team works on the fifth programming puzzle. |
| S6 | Hint obtained | The team successfully obtains a hint. |
| S7 | Hint failed to obtain | The team attempts to obtain a hint but is unsuccessful. |

These states are based on the activity labels recorded in the original `seq_all.csv` file.

### 4. Classification of States

The seven states represent different activities that teams perform during the Escape Room challenge.

At this stage, we do not assume that any state is naturally absorbing. A state is classified as absorbing only if the transition matrix confirms that the process remains in that state with probability 1.

The classification will be verified after constructing the transition matrix in R2.

For R5, if the model does not contain a natural absorbing state, **Puzzle solving 5 (S5)** will be selected as a target state and temporarily treated as an absorbing state.

This will allow us to calculate the probability and expected number of steps required to reach the fifth puzzle for the first time.

### 5. How the Model Represents Team Activities

Each team has a sequence of recorded activities over time.

For example, a team may follow a sequence such as:

Puzzle solving 1 → Hint obtained → Puzzle solving 1 → Puzzle solving 2 → Puzzle solving 3.

This sequence represents how the team's activity changes from one minute to the next.

Our model uses these consecutive observations to calculate the probability of transitioning from one activity to another.

By combining the activity sequences of all teams, we can build a transition matrix that represents the observed behavior across the dataset.

### 6. Modeling Assumptions

To build our model, we make the following assumptions:

1. Each team is treated as one independent process.
2. Each time step represents one minute of the recorded activity.
3. The seven recorded activity categories represent the states of our Markov Chain.
4. Transitions are calculated between consecutive recorded minutes for each team.
5. Missing observations are not treated as additional states or transitions, and transitions are not created across missing intervals.
6. We use a first-order Markov assumption, where the next recorded activity depends on the current activity.

These assumptions allow us to represent the teams' activities using a finite-state model.

### 7. Why We Chose a Markov Chain

A Markov Chain is suitable for this project because the dataset contains real sequences of activities recorded over time.

Each activity can be represented as a state, and changes between consecutive activities can be used to estimate transition probabilities.

We assume that the current activity provides a sufficient summary of the team's progress for estimating the next activity, without requiring the complete history of previous activities.

This is a reasonable simplifying assumption for analyzing the recorded activity sequences, while acknowledging that previous activities may also influence real team behavior.

This makes a Discrete-Time Markov Chain an appropriate mathematical approach for our project.

### 8. What We Want to Discover

Through this model, we aim to investigate:

- **Transition Probabilities:** How likely is a team to move from one activity to another?
- **Puzzle Progression:** How do teams move between the different puzzle-solving stages?
- **Hint Usage:** What activities are likely to follow successful or unsuccessful hint attempts?
- **n-Step Behavior:** How does the distribution of team activities change over multiple minutes?
- **Long-Run Behavior:** What happens to the activity distribution after many transitions?
- **Expected Steps:** How many steps are expected until a selected target activity is reached?

Ultimately, this project uses real educational Escape Room activity data to understand team behavior through Markov Chain modeling.
