import pytest

pytestmark = pytest.mark.assignment("ters_kompliment")


@pytest.mark.parametrize("sequence, expected", [
    ("ATGCCG", "CGGCAT"), ("ATGC", "GCAT"), ("A", "T"), ("T", "A"),
    ("G", "C"), ("C", "G"), ("AAAA", "TTTT"), ("atgc", "GCAT"),
    ("aTgC", "GCAT"), ("ATGCAT", "ATGCAT"), ("", ""),
])
def test_reverse_complement(function, sequence, expected):
    result = function(sequence)
    assert isinstance(result, str)
    assert result == expected


def test_reverse_complement_is_involution(function):
    sequence = "aTGCcGTA"
    assert function(function(sequence)) == sequence.upper()
