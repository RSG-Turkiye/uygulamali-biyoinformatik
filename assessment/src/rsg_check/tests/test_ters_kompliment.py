import pytest

pytestmark = pytest.mark.assignment("ters_kompliment")


@pytest.mark.parametrize("sequence, expected", [
    ("ATGCCG", "CGGCAT"), ("ATGC", "GCAT"), ("A", "T"), ("T", "A"),
    ("G", "C"), ("C", "G"), ("AAAA", "TTTT"), ("atgc", "GCAT"),
    ("aTgC", "GCAT"), ("ATGCAT", "ATGCAT"), ("", ""),
])
def test_ters_kompliment(function, sequence, expected):
    sonuc = function(sequence)
    assert isinstance(sonuc, str)
    assert sonuc == expected


def test_ters_kompliment_iki_kez(function):
    dizi = "aTGCcGTA"
    assert function(function(dizi)) == dizi.upper()
