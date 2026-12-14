"""The alarm clock states its terms, and they are narrow.

Here is the whole machine: one sentence, spoken in the alarm's
own voice, written to entry.txt for the bounty grader to read.
I deliberately left out anything that could make the output
depend on the day, the machine, or a roll of the dice, because
a fixed entry should stay fixed no matter how often it runs.
If the harness sets MAKEFUN_OUTPUT_DIR, that folder receives the
file; otherwise the script falls back to writing into /output.
Either way the bytes inside entry.txt are meant to be identical.
"""

import os

# The excuse itself. Splitting the literal over two source lines
# keeps it readable; Python reassembles it into a single string
# before anything reaches the disk.
LINE = (
    "My job is to make noise, not to make you vertical. "
    "That last part is between you and gravity."
)


def main():
    # Settle on the output folder first and create it if needed,
    # so the write itself is the only thing left that can fail.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


# Guarded entry point: execution writes the file, import does not.
# That separation makes the module safe to poke at from a REPL.
if __name__ == "__main__":
    main()
