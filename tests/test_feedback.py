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


def test_six_digits_exact_match():
    assert feedback([1, 2, 3, 4, 5, 6],
                    [1, 2, 3, 4, 5, 6]) == (6, 0)


def test_six_digits_all_cows():
    assert feedback([1, 2, 3, 4, 5, 6],
                    [6, 5, 4, 3, 2, 1]) == (0, 6)


def test_six_digits_mixed_feedback():
    assert feedback([1, 2, 3, 4, 5, 6],
                    [1, 3, 2, 4, 6, 5]) == (2, 4)


def test_ten_digits_exact_match():
    assert feedback([0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == (10, 0)


def test_ten_digits_all_cows():
    assert feedback([0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
                    [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == (0, 10)


def test_large_number_range():
    assert feedback([10, 25, 100, 500, 1000],
                    [500, 1000, 10, 25, 100]) == (0, 5)


def test_large_numbers_exact_and_misplaced():
    assert feedback([100, 250, 500, 750, 1000],
                    [100, 500, 250, 900, 1000]) == (2, 2)


def test_large_numbers_with_duplicates():
    assert feedback([100, 1000, 500, 100, 250],
                    [700, 100, 900, 100, 500]) == (1, 2)


def test_many_duplicate_digits():
    assert feedback([1, 1, 1, 1, 1, 1],
                    [1, 1, 2, 2, 2, 2]) == (2, 0)


def test_more_duplicates_than_matches():
    assert feedback([5, 5, 5, 5, 5, 5],
                    [5, 5, 5, 2, 2, 2]) == (3, 0)


def test_large_code_with_mixed_duplicates():
    assert feedback([10, 10, 20, 30, 30, 40],
                    [10, 20, 10, 40, 50, 10]) == (1, 3)


def test_large_code_partial_matches():
    assert feedback([12, 34, 56, 78, 90, 123],
                    [12, 56, 34, 100, 123, 200]) == (1, 3)
