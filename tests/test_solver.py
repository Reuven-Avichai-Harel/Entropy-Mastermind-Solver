import Bots
import pytest
from TheGame import feedback


# Checks whether all the feedback entries in the list of attempts are valid.
def test_average_guesses():
    key = [2, 4, 5, 2]
    Trials = Bots.solver(key)
    for Trial in Trials:
        assert feedback(Trial.code, key) == Trial.feedback


def test_average_guesses_fast_solver():
    key = [2, 4, 5, 2]
    Trials = Bots.fast_solver(key)
    for Trial in Trials:
        assert feedback(Trial.code, key) == Trial.feedback


def test_average_guesses_larger_maximum_number():
    key = [10, 4, 8]
    Trials = Bots.solver(key, max_num=10)
    for Trial in Trials:
        assert feedback(Trial.code, key) == Trial.feedback


def test_average_guesses_3_digit_code():
    key = [2, 4, 5]
    Trials = Bots.solver(key)
    for Trial in Trials:
        assert feedback(Trial.code, key) == Trial.feedback


# Checks if the last guess is the key
def test_guessed_the_key():
    key = [3, 2, 5, 2]
    Trials = Bots.solver(key)

    assert Trials[-1].code == key
    assert Trials[-1].feedback == (4, 0)


def test_guessed_the_key_5_digit_code():
    key = [3, 1, 4, 4, 6]
    Trials = Bots.solver(key)

    assert Trials[-1].code == key
    assert Trials[-1].feedback == (5, 0)
