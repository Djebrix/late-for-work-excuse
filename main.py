import os

LINE = "Sorry I'm late \u2014 satnav routed me through a wedding, and the bride kept me hostage till I'd caught the bouquet."

def main():
    # Gate: entry must be exactly one non-empty line of 1-120 chars.
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 120:
        raise ValueError(f"entry line is {len(line)} chars, over the 120-char limit")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
