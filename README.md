# Entropy Mastermind Solver

## An Entropy-Based Approach to Mastermind

## Overview

This project implements an algorithm that solves Mastermind
efficiently, using the entropy formula
from information theory.

The algorithm computes the average information
it gets for all possible guesses, and chooses
the guess with the most information.

Your goal is to find the secret code in the minimum number of guesses

## Game Rules
The game includes a secret code with four numbers between 1 and 6
Then the player has a chance to try to guess the secret code
After every guess the player gets feedback on how close their guess is to the key code
Bull - The number and the place are correct
Cow - The number exists in the code but is not in the correct place
In case that there are several times the same number in the code or in the guess, the feedback will be bulls for every correct number and place. And then the cows will be according to the number of numbers that the player guesses correctly but not in the right place.
For example, the key is [2, 5, 2, 4] and the guess is [5, 2, 6, 4]. It is one bull because the four is in the right place and it gets two more cows because they succeeded in finding two more numbers that exist in the key
The solver uses the feedback and removes impossible answers


## Mathematical Background

### 1. Search Space
The search is for all possible passwords
Four numbers from 1 to 6



$$
|\Omega| = 6^4 = 1296
$$

where $\Omega$ represents the set of all possible secret codes.


### 2. Feedback Function
The feedback formula is a different formula that
return an array with 4 places. every time that
appear the number 2 it's represent bull,
the number 1 represent cows and 0 represent nothing.

Let $k$ denote the key code and $g$ denote a guess.

The feedback function is defined as:

$$
F(g, k) = (B(k, g), C(k, g))
$$

where:

- $B(k,g)$ is the number of Bulls.
- $C(k,g)$ is the number of Cows.

for example: For example, the key is [2, 5, 2, 4] and the guess is [5, 2, 6, 4]. 
The feedback will be [2, 1, 1, 0]

### 3. Candidate Filtering
After receiving feedback, the solver
eliminates all candidates that do not produce
the same feedback.

$S$ Is the Group of all possible password.
$f(g, k)$ Is the feedback for a specific guess $g$.
And $S'$ Is there group after the filtering

$$
S' = \{p \in S \mid F(g, p) = F(g, k)\}
$$

### 4. Entropy-Based Guess Selection

For every set of possible codes $S$, it creates an entropy-based score that represents the most recommended guess for this particular turn.

Define:

$A_S(r,g)$ as a subset of $S$, that contains all codes sharing the same feedback $r$ for the guess $g$:

$$
A_S(r,g)=\{s\in S\mid F(s,g)=r\}
$$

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
g^*=\underset{g}{\operatorname{argmax}}\ H_S(g)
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

## Results

לחשב ביצועים

## Installation

Clone the repository:

~~~bash
git clone YOUR_REPOSITORY_URL
cd entropy_mastermind_solver

## Requirements

- Python 3.x
- pytest (for running the test suite)
~~~

## Usage

Run the project using its main entry point:

```bash
python main.py
```

### Playing the Game

In the `TheGame` file, the `player()` function allows the user to play the game manually.

### Using the Solver

In the `Bots` file, the `solver(arr_key)` function allows you to run the solver for a specific key and observe the solving process.

The `VS_Human()` function allows you to play against the bot when the secret key is unknown. After each turn, the program asks you to provide feedback on the bot's guess.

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

- The current code uses a small space of codes.
- Compute the entropy for every single guess can takes a lot of time. Compute the entropy for every single guess. Takes a lot of time Especially when the search space grows.
- The case depended on a local  computation from a specific term without computing the information after the term.

## Future Improvements

Potential extensions include:

- graphical user interface, in order to show the entropy  for any given possible guess
- Performance optimization.
- Alternative guessing strategies (One let's conclude computation for futurist entropy).

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.



