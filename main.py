"""Ember Boss Line.

Entry for the make.fun bounty "One Line to Your Boss You'd Never
Send". The whole deliverable is one fixed line written to entry.txt
in the output directory: the reply to the Friday-evening "quick
question" that quietly eats a weekend and then returns on Monday
wearing the boss's name.

Deterministic by construction: the line is a constant, nothing is
read from disk or network, and repeated runs emit identical bytes.
Standard library only.
"""

import os

# The line itself. Kept as a single literal so what is graded is
# exactly what is reviewed here, punctuation included.
LINE = "Per your 5:58pm Friday 'quick question': no, I won't spend my weekend fixing the deck you'll present Monday as yours — that's not teamwork, that's a magic trick where I disappear."

# Gate checks, evaluated before anything is written: the entry must
# be 1-200 characters of UTF-8 text, not only white space, and on
# one line with no stray surrounding whitespace. The exact moment
# (5:58pm Friday) and the closing punch must survive any edit.
assert 1 <= len(LINE) <= 200
assert LINE.strip()
assert LINE == LINE.strip()
assert "\n" not in LINE and "\r" not in LINE
assert "5:58pm Friday 'quick question'" in LINE
assert LINE.endswith("a magic trick where I disappear.")


def write_entry() -> None:
    # MAKEFUN_OUTPUT_DIR lets local test runs redirect the output;
    # in grading it is unset and the entry lands in /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory if absent, but never remove or recreate
    # it: under the grader /output is a mount point, so only the
    # file inside it is ours to write.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    write_entry()
