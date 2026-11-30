from Bots import solver
import pytest
from TheGame import feedback


# Checks whether all the feedback entries in the list of attempts are valid.
def test_average_guesses():
    key = [2, 4, 5, 2]
    Trials = solver(key)
    for Trial in Trials:
        assert feedback(Trial.code, key) == Trial.feedback


# Checks if the last guess is the key
def test_guessed_the_key():
    key = [3, 2, 5, 2]
    Trials = solver(key)

    assert Trials[-1].code == key
    assert Trials[-1].feedback == (4, 0)
