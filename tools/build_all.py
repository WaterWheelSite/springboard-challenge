#!/usr/bin/env python3
"""Regenerate the Springboard Challenge design package deterministically."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
STEPS = [
    "verify_level_solutions.py",
    "build_world.py",
    "build_media.py",
    "build_registers.py",
    "build_qa.py",
    "build_id_registry.py",
]


def main():
    for step in STEPS:
        print(f"--- {step} ---")
        subprocess.run([sys.executable, str(TOOLS / step)], cwd=str(ROOT), check=True)
    print("--- validate_package.py ---")
    subprocess.run([sys.executable, str(TOOLS / "validate_package.py")], cwd=str(ROOT), check=True)


if __name__ == "__main__":
    main()
