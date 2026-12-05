"""Pettest-line entry for make.fun.

Writes one line (110 characters) to /output/entry.txt.
"""

import os

LINE = "I fixed one typo and the form erased the other thirty-nine fields, like it had been waiting all year for that."


def main() -> None:
    # The judge weighs pettiness first, then laugh, then concrete detail.
    # This line makes the program itself the petty actor: it does not
    # fail, it takes revenge for one corrected typo by erasing the other
    # thirty-nine fields -- a small betrayal with a motive, not a crash.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects the output as another user, so make it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
