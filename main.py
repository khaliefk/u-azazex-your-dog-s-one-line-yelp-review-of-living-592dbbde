#!/usr/bin/env python3
"""Write one Yelp-style review of living with Gary, from his dog's point of view."""
import os

LINE = (
    "★★★☆☆ Came home smelling of Mrs Patel's spaniel and said "
    "'it meant nothing.' I have a nose, Gary. Would return anyway; "
    "I sleep across his warm feet nightly, partly love, partly border control."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
