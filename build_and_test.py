#!/usr/bin/env python3
"""Compile the program with Gradle, then run the TextTest suite in texttests/ in the console.

Usage: python3 build_and_test.py [extra texttestc arguments, e.g. -t SingleRow]

Exits with TextTest's exit code: 0 only when every test passed.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent


def main() -> int:
    gradlew = REPO / ("gradlew.bat" if os.name == "nt" else "gradlew")
    build = subprocess.run([str(gradlew), "-q", "classes"], cwd=REPO)
    if build.returncode != 0:
        print("Gradle build failed, not running the tests", file=sys.stderr)
        return build.returncode

    texttestc = shutil.which("texttestc")
    command = [texttestc] if texttestc else ["uvx", "--from", "texttest", "texttestc"]
    command += ["-d", str(REPO / "texttests"), "-a", "ms", "-con", *sys.argv[1:]]
    # stdin must end, or TextTest waits forever at its "Approve?" prompt for each failed test
    result = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    if "Rejected Application" in result.stdout + result.stderr:
        print("No tests were run", file=sys.stderr)
        return 1
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
