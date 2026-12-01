full_name:Minesweeper
filename_convention_scheme:standard

# The test rig runs 'java com.minesweep.MinefieldScanner' on the classes Gradle compiled.
# Compile first: './gradlew texttest' does it for you, or './gradlew classes'.
executable:${TEXTTEST_ROOT}/test_rig.py

# The program appends to 'minesweeper.log' in its working folder (the sandbox).
# It logs where it found each mine, which helps tell a reading bug from a counting bug.
[collate_file]
log:minesweeper.log
[end]

[run_dependent_text]
# Each log line starts with the milliseconds part of the time it was logged,
# e.g. "501 found mine at (0, 0)"
log:^\d{1,3} {REPLACE <ms> }
[end]
