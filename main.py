"""The Useless Invention Pitch Tank entry.

Writes a single-line pitch for a completely useless everyday invention
to MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network,
no timestamps: the output is byte-identical on every run.
"""

import os

ENTRY = (
    "Investors, meet the Umbrella for Fish: fully waterproof, breathable, "
    "and completely unrequested by fish \u2014 we are seeking $1.5M to bring "
    "dryness to a market that is already wet."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text
    # on a single line; fail loudly here rather than shipping a bad entry.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
