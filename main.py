"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I added a 400-line config to print hello world so we could "
    "feature-flag it to 1% of users first, in case the world "
    "wasn't ready to be greeted."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
