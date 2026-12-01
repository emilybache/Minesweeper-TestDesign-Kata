# TextTest tests for Minesweeper

Each test is a folder: `stdin.ms` is the input, and `stdout.ms`, `stderr.ms` and `log.ms` are the
approved results.

## Running them

From the top folder of the repo:

    ./gradlew texttest

This compiles the program, then runs the tests in the console. The build fails if any test fails.
To view the differences and approve results, compile and then use the TextTest GUI:

    ./gradlew classes
    texttest -d texttests -a ms

TextTest runs `test_rig.py`, which runs `java com.minesweep.MinefieldScanner` on the classes Gradle
compiled (`build/classes/java/main`). It doesn't compile them itself, so after changing the code run
`./gradlew classes` (or `./gradlew texttest`) before running the tests again in the GUI.

## The failing tests show the bug

The approved results are the **right** answers. They were made by running a copy of the program
with the bug fixed, then checked: `Sample` matches `ATOutput.txt`, and the others were checked by
hand against the rules in the top-level README. Five tests fail against the code as it
is:

| Fails | Passes |
|---|---|
| Sample, LargeField, SingleRow, MineInMiddle, SurroundedByMines | NoFields, NoMines, SingleMine, SingleColumn, AllMines |

Before opening a diff, look at which tests failed. A single column of fields works, but a single row
doesn't, so the bug is horizontal. In `SingleRow` the hints around the mine are shifted one column
to the left:

    -00001*1000
    +00011*0000

Every `log` result still passes: the program finds the mines in the right places, so the bug is in
how it counts the neighbours, not in how it reads the input.

Don't approve the failing results. Fix the bug, and the tests pass.

## Scenarios

Tested:
- `Sample`: the sample input from the README (`ATInput.txt`), two fields. Also checks the
  `Field #n:` headings and the blank line between fields.
- `LargeField`: a 7x16 field with mines next to each other and near the edges. This is `demo.txt`
  with its first line corrected: `demo.txt` says `8 16` but has only 7 rows, so the program reads
  `0 0` as the 8th row and crashes.
- `NoFields`: only the `0 0` terminator. Prints nothing.
- `SingleMine` and `NoMines`: the smallest fields, 1x1.
- `SingleRow` and `SingleColumn`: one mine in a 1x10 and a 10x1 field.
- `AllMines`: a field with no hints to work out.
- `MineInMiddle`: one mine with all 8 neighbours inside the field.
- `SurroundedByMines`: the largest possible hint, 8.

Checked in every test: stdout, stderr (empty), the exit code (0) and `minesweeper.log`, with the
milliseconds at the start of each log line filtered out.

Not tested, on purpose:
- Input that breaks the rules in the README (a row shorter than the width, a field bigger than
  100x100, a missing `0 0` line). The README says nothing about what should happen.
- A run that appends to an existing `minesweeper.log`: every test starts with an empty sandbox.
