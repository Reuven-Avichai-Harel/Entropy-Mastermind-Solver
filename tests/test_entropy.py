import pytest
from InformationFunctions import entropy
import numpy as np


def test_equals_entropy():
    n = 10
    assert entropy([1/n for _ in range(n)]) == pytest.approx(np.log2(n))


def test_entropy_probability_of_one():
    assert entropy([0, 0, 0, 0, 1, 0, 0, 0, 0]) == 0


def test_entropy_two_equal_probabilities():
    assert entropy([0, 0.5, 0, 0, 0, 0, 0, 0, 0.5, 0, 0]) == 1


def test_unequal_probabilities():
    assert entropy([0.25, 0.75]) == pytest.approx(-(0.25 * np.log2(0.25) + 0.75 * np.log2(0.75)))


def test_four_equal_probabilities():
    assert entropy([0.25, 0.25, 0.25, 0.25]) == 2
