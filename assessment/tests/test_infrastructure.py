import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).parents[2]
CLI = [sys.executable, "-m", "rsg_check"]


def run(tmp_path, files, *args):
    for name, content in files.items():
        (tmp_path / name).write_text(content, encoding="utf-8")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "assessment" / "src")
    env["PYTHONUTF8"] = "1"
    return subprocess.run(CLI + [str(tmp_path), *args], text=True, capture_output=True, env=env, timeout=10)


GOOD = {
    "1_ters_kompliment.py": "def ters_kompliment(s):\n    tamamlayicilar = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}\n    sonuc = ''\n    for baz in s.upper():\n        sonuc += tamamlayicilar[baz]\n    return sonuc[::-1]\n",
    "2_mutasyon_tanimi.py": "def mutasyonlari_belirle(a, b):\n    if len(a) != len(b):\n        return None\n    mutasyonlar = []\n    a = a.upper()\n    b = b.upper()\n    for i in range(len(a)):\n        if a[i] != b[i]:\n            mutasyonlar.append({'konum': i + 1, 'referans': a[i], 'alternatif': b[i]})\n    return mutasyonlar\n",
    "3_rna_translasyon.py": "T = {'AUG': 'M', 'GCU': 'A', 'UAA': '*'}\ndef rna_cevir(s):\n    s = s.upper()\n    sonuc = ''\n    i = 0\n    while i + 2 < len(s):\n        kodon = s[i] + s[i + 1] + s[i + 2]\n        amino_asit = T[kodon]\n        if amino_asit == '*':\n            break\n        sonuc += amino_asit\n        i += 3\n    return sonuc\n",
    "4_gc_orani.py": "def gc_orani_hesapla(s):\n    if s == '':\n        return 0.0\n    s = s.upper()\n    gc_sayisi = 0\n    for baz in s:\n        if baz == 'G' or baz == 'C':\n            gc_sayisi += 1\n    return float(gc_sayisi / len(s) * 100)\n",
}


def test_good_assignment_passes(tmp_path):
    result = run(tmp_path, GOOD, "ters_kompliment")
    assert result.returncode == 0, result.stdout + result.stderr


def test_bad_assignment_fails(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": "def ters_kompliment(s): return s\n"}, "ters_kompliment")
    assert result.returncode != 0


def test_missing_file_is_reported_and_other_assignments_continue(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": GOOD["1_ters_kompliment.py"]})
    assert result.returncode != 0
    assert "Dosya bulunamad" in result.stdout + result.stderr


def test_syntax_error_is_reported(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": "def ters_kompliment(:\n"}, "ters_kompliment")
    assert result.returncode != 0
    assert "SyntaxError" in result.stdout + result.stderr


def test_help_and_version():
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "assessment" / "src")
    env["PYTHONUTF8"] = "1"
    assert subprocess.run(CLI + ["--help"], env=env, capture_output=True, text=True).returncode == 0
    assert subprocess.run(CLI + ["--version"], env=env, capture_output=True, text=True).returncode == 0
