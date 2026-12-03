# Entropy Mastermind Solver

## An Entropy-Based Approach to Mastermind

## Overview

This project implements an algorithm that solves Mastermind
efficiently, using the entropy formula
from information theory.

The algorithm computes the expected information
it gets for all possible guesses, and chooses
the guess with the most information.

The goal is to identify the secret code using as few guesses as possible.


## Game Rules
The game starts with a secret code consisting of four numbers, each ranging from 1 to 6.
Then the player has a chance to try to guess the secret code
After every guess the player gets feedback on how close their guess is to the key code
- **Bull:** A digit is correct and appears in the correct position.
- **Cow:** A digit appears in the secret code but is in the wrong position.
Repeated numbers are handled without double-counting. First, all exact matches (Bulls) are identified and removed from consideration. Then, the remaining digits are compared to count the Cows, ensuring that each digit in the secret code can only be matched once.

For example, if the secret code is `[2, 5, 2, 4]` and the guess is `[5, 2, 6, 4]`, the feedback is `(1, 2)`: one Bull for the correctly positioned `4`, and two Cows for the misplaced `5` and `2`.


## Mathematical Background

### 1. Search Space
The search is for all possible passwords
Four numbers from 1 to 6

$$
|\Omega| = 6^4 = 1296
$$

where $\Omega$ represents the set of all possible secret codes.


### 2. Feedback Function

After each guess, the system gives feedback on how close the guess is to the key.

Let $k$ denote the key code and $g$ denote a guess.

The feedback function is defined as:

$$
F(k, g) = (B(k, g), C(k, g))
$$

where:

- $B(k,g)$ is the number of Bulls.
- $C(k,g)$ is the number of Cows.

### 3. Candidate Filtering
After receiving feedback, the solver
eliminates all candidates that do not produce
the same feedback.

Let $S$ denote the current set of candidate codes.

Given a guess $g$ and the feedback $r$ received from the secret code, the solver constructs a new candidate set $S'$ by removing all codes that would produce a different feedback.

Formally:

```math
S' = \left\{ p \mid p \in S, F(p, g)=F(k, g) \right\}
```

### 4. Entropy-Based Guess Selection

For each possible guess $g$, the solver calculates an entropy score based on the distribution of feedback outcomes over the current candidate set $S$.

This score measures the expected information provided by the guess.

Let $A_S(r,g)$ denote the subset of candidate codes in $S$ that produce feedback $r$ when compared with the guess $g$.

```math
A_S(r,g) = \left\{s \mid s \in S, F(s, g)=r\right\}
```

And $P_S(r,g)$ is the probability of getting a feedback $r$ for the guess $g$, in the group $S$.

$$
P_S(r,g)=\frac{|A_S(r,g)|}{|S|}
$$

Therefore, the entropy for a specific guess $g$ in the group $S$ is:

$$
H_S(g)=-\sum_r P_S(r,g)\log_2 P_S(r,g)
$$

The solver selects the guess with the highest entropy:

$$
g^* = \arg\max_{g \in S} H_S(g)
$$


The possibility of getting more information with
this specific guess increases when
the entropy for this guess gets higher.

## Algorithm
The algorithm follows these steps:

1. Generating a set with all possible codes.
2. Choosing a guess from the set.
3. Computing the distribution of feedbacks for this guess.
4. Computing the entropy for this guess.
5. Repeating this process for all possible guesses.
6. Choosing the guess with the highest entropy.
7. Checking the feedback for this guess against the key.
8. Filtering the set of all possible codes according to the feedback.
9. Repeating this cycle until the code is cracked.

In the project, there are faster solvers. For any given solve process,
the first guess takes the most time to compute. Using a previous solver
for the classic version (four numbers between 1 and 6), the best opening
guess is four different numbers. The fastest solvers don't compute the first
guess; instead, they start with a known optimal guess.

## Project Structure

~~~
entropy_mastermind_solver/
│
├── tests/
│   ├── test_entropy.py
│   ├── test_feedback.py
│   ├── test_filtering.py
│   └── test_solver.py
│
├── Bots.py
├── ExperimentsAndStatistics.py
├── InformationFunctions.py
├── main.py
├── OneTrial.py
├── ProprietyTests.py
├── TheGame.py
│
├── LICENSE
└── README.md
~~~

## Main Components

- **Bots.py** – Contains the solver.

- **InformationFunctions.py** – Mathematical and information-theoretic functions (such as entropy and normalization) used by the solver.

- **main.py** – Computes average trials and runs the main program.

- **OneTrial.py** – Contains the logic and data for a single trial.

- **ProprietyTests.py** – Contains correctness and consistency checks for inputs.

- **TheGame.py** – Implements the game mechanics and feedback generation.

- **ExperimentsAndStatistics** - Includes functions that perform experiments and statistics regarding the form of the solution.

## Results

Benchmark across all $6^4 = 1,296$ possible secret codes:

| Metric                                                                 | Value                                                                |
|:-----------------------------------------------------------------------|:---------------------------------------------------------------------|
| **Total codes evaluated**                                              | 1,296                                                                |
| **Mean guesses**                                                       | 4.4653 (~4.47)                                                       |
| **Recommended first guess**                                            | [1, 2, 3, 4] Or all the other symmetric variations of the code.      |
| **Mean guesses for a 5-digit key using digits from 1 to 6**            | 4.808 (~4.8) (Calculated for a random sample of 500 different keys.) |
| **Recommended first guess for a 5-digit key using digits from 1 to 6** | [1, 1, 2, 2, 3] Or all the other symmetric variations of the code.   |
| **Mean guesses for a 4-digit key using digits from 1 to 7**            | 4.80092 (~4.8)                                                       |    
| **Recommended first guess for a 4-digit key using digits from 1 to 7** | [1, 2, 3, 4] Or all the other symmetric variations of the code.      |    


## Installation

Make sure Python 3 is installed on your system.

1. Clone the repository:

```bash
git clone https://github.com/Reuven-Avichai-Harel/Entropy-Mastermind-Solver.git
```

2. Navigate to the project directory:

```bash
cd Entropy-Mastermind-Solver
```

3. Run the solver:

```bash
python main.py
```

### Running Tests

The solver itself requires no external dependencies and uses only Python's standard library.

To run the project's tests, install the required testing dependencies:


```bash
python -m pip install --user pytest numpy
```

Then execute:

```bash
python -m pytest
```

The solver itself requires no external dependencies and uses only Python's standard library.

## Usage

Run the project using its main entry point:

```bash
python main.py
```

### Playing the Game

In the `TheGame` file, the `player()` function allows the user to play the game manually.

### Using the Solver

In the `Bots` file, the `solver(arr_key, max_num=6)` 
and `fast_solver(arr_key, max_num=6, opening_guess=[1, 2, 3, 4])` functions allows you to run the solver for a specific key and observe the solving process.
These functions cover every key size and every maximum number size that the key can accommodate.

The `VS_Human()` and `fast_VS_Human()` functions allows you to play against the bot when the secret key is unknown. After each turn, the program asks you to provide feedback on the bot's guess.

In the `ExperimentsAndStatistics` file, the `computing_average_guesses(length_key=4, max_num=6, test_group_size=0)` function ar calculates the average number of moves for all possible keys.

The `optimal_opening_guess(length_key, max_num)` function ar calculates the most optimal opening for an initial state, and they also return the entropy score that every other guess received.

## Testing

Run the test suite:

~~~
pytest
~~~

- The tests should verify:
- Feedback calculation correctness.
- Candidate filtering consistency.
- Entropy calculation correctness.
- Solver termination and solution validity.

## Limitations

- **Computational Complexity:** Calculating the entropy for every possible guess requires evaluating each guess against every remaining candidate. This can become computationally expensive as the search space grows.

## Future Improvements

Potential extensions include:

- graphical user interface, in order to show the entropy  for any given possible guess
- Performance optimization.
- Alternative Guessing Strategies: Explore strategies that consider future information gain and potential subsequent guesses, rather than maximizing entropy only at the current turn.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
