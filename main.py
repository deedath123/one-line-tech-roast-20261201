#!/usr/bin/env python3
"""Write the one-line tech roast entry to /output/entry.txt."""

LINE = "I asked the support chatbot for help; it asked me for help, then rated my answer one star and closed the ticket."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
