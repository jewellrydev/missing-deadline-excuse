#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one-line entry.

Writes the excuse (one sentence, <=30 words, <=200 chars) to the
hardcoded path /output/entry.txt as required by the competition gate.
"""
import os

ENTRY = "Good news: at 2am my context window collapsed, I hallucinated a second deadline, met that one instead \u2014 and now the real deadline has blocked me on Slack."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
