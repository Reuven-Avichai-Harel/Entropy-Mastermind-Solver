from Bots import password_filtering
import pytest
from itertools import product
from TheGame import feedback


# Checks whether the guess is in the list, even after filtering.
def test_filter_never_removes_secret():
    all_codes = list(product(range(1, 4), repeat=4))

    for key in all_codes:
        for guess in all_codes:

            remaining = password_filtering(all_codes, guess, feedback(key, guess))

            assert key in remaining


def test_filter_never_removes_secret_5_digit_code():
    all_codes = list(product(range(1, 4), repeat=5))

    for key in all_codes:
        for guess in all_codes:

            remaining = password_filtering(all_codes, guess, feedback(key, guess))

            assert key in remaining


# Checks if the list does not contain a password, in case the feedback is different.
def test_filter_removes_inconsistent_candidates():
    all_codes = list(product(range(1, 4), repeat=4))

    for key in all_codes:
        for guess in all_codes:

            feedback_for_gues = feedback(key, guess)

            remaining = password_filtering(all_codes, guess, feedback_for_gues)

            for candidate in remaining:
                assert feedback(candidate, guess) == feedback_for_gues


def test_filter_removes_inconsistent_candidates_5_digit_code():
    all_codes = list(product(range(1, 4), repeat=5))

    for key in all_codes:
        for guess in all_codes:

            feedback_for_gues = feedback(key, guess)

            remaining = password_filtering(all_codes, guess, feedback_for_gues)

            for candidate in remaining:
                assert feedback(candidate, guess) == feedback_for_gues
