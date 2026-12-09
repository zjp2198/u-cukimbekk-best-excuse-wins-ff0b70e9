"""Best Excuse Wins — writes one killer excuse for missing a deadline."""

# Gate: /output/entry.txt must be one sentence, 1-140 characters, not blank.
import os

EXCUSE = "I didn't miss the deadline \u2014 my calendar did, and it had the nerve to remind me about it this morning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    # No trailing newline: the file holds exactly the excuse, nothing more.
    print(f"Wrote {len(EXCUSE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
