full_name:Minesweeper
filename_convention_scheme:standard

# Runs 'java com.minesweep.MinefieldScanner', with the classes Gradle compiled
# (see environment.ms). Compile first: ./gradlew classes (build_and_test.py does it for you).
interpreter:java
executable:com.minesweep.MinefieldScanner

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
