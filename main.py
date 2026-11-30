#!/usr/bin/env python3
"""Write the one-line tech roast entry to /output/entry.txt."""

LINE = "I asked the support chatbot for help; it asked me for help, then rated my answer one star and closed the ticket."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
