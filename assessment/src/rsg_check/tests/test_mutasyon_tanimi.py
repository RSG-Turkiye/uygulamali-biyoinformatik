import pytest

pytestmark = pytest.mark.assignment("mutasyon_tanimi")


@pytest.mark.parametrize("reference, sample, expected", [
    ("ATGCTA", "ATACTG", [{"konum": 3, "referans": "G", "alternatif": "A"}, {"konum": 6, "referans": "A", "alternatif": "G"}]),
    ("AT", "AT", []), ("a", "g", [{"konum": 1, "referans": "A", "alternatif": "G"}]),
    ("ATGC", "GCAT", [{"konum": 1, "referans": "A", "alternatif": "G"}, {"konum": 2, "referans": "T", "alternatif": "C"}, {"konum": 3, "referans": "G", "alternatif": "A"}, {"konum": 4, "referans": "C", "alternatif": "T"}]),
    ("", "", []), ("AT", "A", None), ("aTgC", "AtGc", []),
])
def test_detect_mutations(function, reference, sample, expected):
    result = function(reference, sample)
    assert result == expected
    if result is not None:
        assert isinstance(result, list)
        assert [x["konum"] for x in result] == sorted(x["konum"] for x in result)
        for item in result:
            assert set(item) == {"konum", "referans", "alternatif"}
            assert item["referans"].isupper() and item["alternatif"].isupper()


def test_first_and_last_positions(function):
    assert function("ATGC", "TTGA") == [{"konum": 1, "referans": "A", "alternatif": "T"}, {"konum": 4, "referans": "C", "alternatif": "A"}]
