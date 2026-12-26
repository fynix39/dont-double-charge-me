import os

LINE = "Shh, no shower, no breakfast, coffee in the travel mug — that's nineteen minutes I've paid, so we're even till 6:49, don't double-charge me."


def main():
    if not (1 <= len(LINE) <= 160) or "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line of 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
