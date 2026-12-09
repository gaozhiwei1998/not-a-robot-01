"""Entry for make.fun competition u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.

Writes one text to /output/entry.txt (gate: 250 chars).
"""
import os

LINE = 'I am not a robot: I have cried at a printer, apologised to a Roomba, and once argued with a self-checkout machine until it apologised back.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
