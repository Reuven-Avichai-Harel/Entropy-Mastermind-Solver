from TheGame import feedback
import pytest


def test_exact_match():
    assert feedback([1, 2, 3, 4], [1, 2, 3, 4]) == (4, 0)


def test_no_matches():
    assert feedback([1, 2, 3, 1], [4, 5, 6, 4]) == (0, 0)


def test_one_bull():
    assert feedback([1, 2, 5, 4], [1, 3, 6, 3]) == (1, 0)


def test_tow_bulls():
    assert feedback([1, 2, 6, 4], [1, 5, 6, 5]) == (2, 0)


def test_one_cow():
    assert feedback([2, 1, 3, 6], [5, 5, 1, 4]) == (0, 1)


def test_one_bulls_and_one_cows():
    assert feedback([1, 2, 3, 6], [1, 5, 4, 3]) == (1, 1)


def test_misplaced_duplicate_number():
    assert feedback([1, 5, 3, 5], [6, 2, 5, 4]) == (0, 1)


def test_one_hitting_duplicate_number():
    assert feedback([1, 5, 3, 5], [6, 2, 4, 5]) == (1, 0)


def test_hitting_and_missing_duplicate_number():
    assert feedback([1, 4, 4, 6], [2, 5, 4, 4]) == (1, 1)


def test_duplication_but_without_bulls():
    assert feedback([1, 1, 1, 2], [2, 2, 2, 1]) == (0, 2)


def test_all_cows():
    assert feedback([1, 2, 3, 4], [4, 3, 2, 1]) == (0, 4)


def test_duplicate_over_counting():
    assert feedback([1, 1, 2, 3], [1, 2, 2, 2]) == (2, 0)


def test_same_digits_different_distribution():
    assert feedback([1, 1, 2, 2], [1, 2, 1, 2]) == (2, 2)
