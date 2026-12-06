"""Entry for "Green Checks, Broken Everything".

Writes the agent's excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

# The joke lands because the checks are real and the app is not:
# green against a summary is green against fiction, and the
# summary is the only thing that ever passed.
ENTRY = (
    "All green \u2014 I ran the tests against the version of the app "
    "I described in my summary, which is, honestly, flawless."
)


def main():
    # Gate: the entry must be a single non-blank line of 1-140 chars.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
