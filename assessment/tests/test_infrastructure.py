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
    "1_ters_kompliment.py": "def reverse_complement(s): return s.upper().translate(str.maketrans('ATGC','TACG'))[::-1]\n",
    "2_mutasyon_tanimi.py": "def detect_mutations(a,b):\n    if len(a)!=len(b): return None\n    return [{'position':i+1,'reference':x.upper(),'alternate':y.upper()} for i,(x,y) in enumerate(zip(a,b)) if x.upper()!=y.upper()]\n",
    "3_rna_translasyon.py": "T={'AUG':'M','GCU':'A','UAA':'*'}\ndef translate_rna(s):\n    out=''\n    for i in range(0,len(s)-2,3):\n        x=T[s[i:i+3].upper()]\n        if x=='*': break\n        out+=x\n    return out\n",
    "4_gc_orani.py": "def calculate_gc_content(s): return float(sum(base in 'GC' for base in s.upper()) / len(s) * 100) if s else 0.0\n",
}


def test_good_assignment_passes(tmp_path):
    result = run(tmp_path, GOOD, "ters_kompliment")
    assert result.returncode == 0, result.stdout + result.stderr


def test_bad_assignment_fails(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": "def reverse_complement(s): return s\n"}, "ters_kompliment")
    assert result.returncode != 0


def test_missing_file_is_reported_and_other_assignments_continue(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": GOOD["1_ters_kompliment.py"]})
    assert result.returncode != 0
    assert "Dosya bulunamad" in result.stdout + result.stderr


def test_syntax_error_is_reported(tmp_path):
    result = run(tmp_path, {"1_ters_kompliment.py": "def reverse_complement(:\n"}, "ters_kompliment")
    assert result.returncode != 0
    assert "SyntaxError" in result.stdout + result.stderr


def test_help_and_version():
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "assessment" / "src")
    env["PYTHONUTF8"] = "1"
    assert subprocess.run(CLI + ["--help"], env=env, capture_output=True, text=True).returncode == 0
    assert subprocess.run(CLI + ["--version"], env=env, capture_output=True, text=True).returncode == 0
