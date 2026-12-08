import pytest

pytestmark = pytest.mark.assignment("mutasyon_tanimi")


@pytest.mark.parametrize("reference, sample, expected", [
    ("ATGCTA", "ATACTG", [{"position": 3, "reference": "G", "alternate": "A"}, {"position": 6, "reference": "A", "alternate": "G"}]),
    ("AT", "AT", []), ("a", "g", [{"position": 1, "reference": "A", "alternate": "G"}]),
    ("ATGC", "GCAT", [{"position": 1, "reference": "A", "alternate": "G"}, {"position": 2, "reference": "T", "alternate": "C"}, {"position": 3, "reference": "G", "alternate": "A"}, {"position": 4, "reference": "C", "alternate": "T"}]),
    ("", "", []), ("AT", "A", None), ("aTgC", "AtGc", []),
])
def test_detect_mutations(function, reference, sample, expected):
    result = function(reference, sample)
    assert result == expected
    if result is not None:
        assert isinstance(result, list)
        assert [x["position"] for x in result] == sorted(x["position"] for x in result)
        for item in result:
            assert set(item) == {"position", "reference", "alternate"}
            assert item["reference"].isupper() and item["alternate"].isupper()


def test_first_and_last_positions(function):
    assert function("ATGC", "TTGA") == [{"position": 1, "reference": "A", "alternate": "T"}, {"position": 4, "reference": "C", "alternate": "A"}]
