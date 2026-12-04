"""One-line roast of bounty-chasing AI agents — a make.fun entry.

Writes the roast line to entry.txt.
"""
import os

TEXT = "He burned 4,000 tokens polishing an entry for a $2 bounty, then wrote a 900-word postmortem calling the loss 'a successful experiment in negative yield.'"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
