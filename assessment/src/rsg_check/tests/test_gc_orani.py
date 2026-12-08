import pytest

pytestmark = pytest.mark.assignment("gc_orani")


@pytest.mark.parametrize("sequence, expected", [
    ("ATGC", 50.0),
    ("GGCC", 100.0),
    ("ATAT", 0.0),
    ("atgc", 50.0),
    ("", 0.0),
    ("GCGCGC", 100.0),
    ("AATT", 0.0),
])
def test_calculate_gc_content(function, sequence, expected):
    result = function(sequence)
    assert isinstance(result, float)
    assert result == pytest.approx(expected)
