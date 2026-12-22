"""Write the one-line excuse to /output/entry.txt for the judge."""

import os

EXCUSE = (
    "Sorry, I typed a flawless reply to you in a dream last night, "
    "then spent all day politely waiting for dream-me to wake up and press send."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
