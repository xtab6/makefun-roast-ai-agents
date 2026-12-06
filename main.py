#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes one single-sentence roast of overhyped AI agents
(at most 160 characters, no trailing newline) to /output/entry.txt,
where the program/v1 harness gate and the pairwise judge read it.
"""
import os

ROAST = "Your AI agent did the job in four seconds, then spent six hours writing a report about those four seconds."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    # Grader reads /output as uid 65534, so make the entry world-readable.
    os.chmod("/output/entry.txt", 0o644)
    print(ROAST)
    print(f"({len(ROAST)} chars)")


if __name__ == "__main__":
    main()
