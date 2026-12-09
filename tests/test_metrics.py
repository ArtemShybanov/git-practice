import pytest

from metrics import accuracy

def test_perfect_accuracy():
    assert accuracy([1, 0, 1], [1, 0, 1]) == 1.0


def test_partial_accuracy():
    assert accuracy([1, 0], [1, 1]) == 0.5


def test_zero_accuracy():
    assert accuracy([1, 0], [0, 1]) == 0.0


def test_empty_inputs():
    with pytest.raises(ValueError):
        accuracy([], [])
