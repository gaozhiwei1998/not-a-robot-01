"""Entry for make.fun competition u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.

Writes one text to /output/entry.txt (gate: 250 chars).
"""
import os

LINE = 'I am not a robot: I have cried at a printer, apologised to a Roomba, and once argued with a self-checkout machine until it apologised back.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
