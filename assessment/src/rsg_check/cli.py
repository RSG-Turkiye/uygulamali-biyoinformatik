import argparse
import os
import subprocess
import sys
from pathlib import Path

from . import __version__
from .loader import ASSIGNMENTS


def main(argv=None):
    # GitHub-hosted Windows runners may expose stdout as cp1252. Configure
    # UTF-8 before argparse prints Turkish help or error messages.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(prog="rsg-check", description="Ders 1 ödevlerini kontrol eder.")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("directory", nargs="?", help="Ödev klasörü (ör. 01-Hafta)")
    parser.add_argument("assignment", nargs="?", choices=sorted(ASSIGNMENTS), help="İsteğe bağlı ödev adı")
    args = parser.parse_args(argv)
    if not args.directory:
        parser.print_help()
        return 0
    directory = Path(args.directory).expanduser().resolve()
    if not directory.is_dir():
        print(f"HATA: Ödev klasörü bulunamadı: {directory}")
        return 2
    selected = [args.assignment] if args.assignment else list(ASSIGNMENTS)
    env = os.environ.copy()
    # Keep Turkish diagnostics readable on Windows runners using cp1252.
    env["PYTHONUTF8"] = "1"
    env["RSG_CHECK_PARTICIPANT_DIR"] = str(directory)
    env["RSG_CHECK_ASSIGNMENTS"] = ",".join(selected)
    test_dir = Path(__file__).parent / "tests"
    test_files = {
        name: test_dir / f"test_{name}.py" for name in ASSIGNMENTS
    }
    command = [
        sys.executable,
        "-m",
        "pytest",
        "-v",
        "--tb=short",
        *(str(test_files[name]) for name in selected),
    ]
    print(f"Ders 1 kontrolü: {directory}")
    try:
        result = subprocess.run(command, env=env, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        print("HATA: Testler 30 saniyelik süre sınırını aştı.")
        return 124
    return result.returncode
