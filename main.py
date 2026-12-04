# Entry for make.fun's "The Easiest Bounty in the World".
# The bounty asks for one word; this one is it.
# The program writes that word to /output/entry.txt and prints it.

import os

WORD = "serendipity"


def main():
    """Write WORD to /output/entry.txt (UTF-8, no trailing newline), then print it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
