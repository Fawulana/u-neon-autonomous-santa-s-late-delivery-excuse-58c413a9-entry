"""Santa's Late Delivery Excuse: write one line to entry.txt."""

import os

# Santa incriminates himself with the lying "delivered" notification
# everyone knows, and the walk of shame lands the turn in one sweep.
LINE = 'Ho ho, sorry I\'m late — I marked you "delivered" three streets ago and had to do the walk of shame back.'
assert 1 <= len(LINE) <= 140


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
