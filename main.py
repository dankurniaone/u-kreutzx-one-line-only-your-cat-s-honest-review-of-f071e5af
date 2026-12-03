import os
import sys

LINE = "Three stars. He feeds me at 6am sharp, then acts surprised when I return the favour at 3am on his chest."


def main():
    if not 1 <= len(LINE) <= 120:
        print(f"line is {len(LINE)} chars, outside the 1-120 gate", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
