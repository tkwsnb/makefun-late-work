from pathlib import Path

SETUP_CLAUSE = "My alarm went off, my cat sat on it"
OUTCOME_CLAUSE = "and by the time I negotiated her release, the train had left without me."
ENTRY_TEXT = ", ".join((SETUP_CLAUSE, OUTCOME_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
