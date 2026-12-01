#!/usr/bin/env python3
"""Test rig: runs the Minesweeper program the way a user does, for TextTest.

Runs 'java com.minesweep.MinefieldScanner' on the classes Gradle compiled, in the current folder
(TextTest's sandbox, where 'minesweeper.log' is written), with this process's stdin, stdout and
stderr, and exits with the program's exit code.

The classes must be compiled first, e.g. with './gradlew texttest' or './gradlew classes'.
It doesn't compile them itself: it would run once per test, all in parallel.
"""
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLASSES = REPO / "build" / "classes" / "java" / "main"
MAIN_CLASS = "com.minesweep.MinefieldScanner"


def main() -> int:
    if not CLASSES.is_dir():
        print(f"No compiled classes in {CLASSES}. Compile first: ./gradlew classes", file=sys.stderr)
        return 1
    java_home = os.environ.get("JAVA_HOME")
    java = str(Path(java_home) / "bin" / "java") if java_home else "java"
    return subprocess.run([java, "-cp", str(CLASSES), MAIN_CLASS]).returncode


if __name__ == "__main__":
    sys.exit(main())
