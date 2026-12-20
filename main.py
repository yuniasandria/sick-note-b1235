import os

ENTRY = "At 6 a.m. my throat turned into a kazoo and my nose whistled backup, so I'm sparing the office an 8-hour concert from bed."


def main():
    out_dir = (
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    # ENTRY_OUT may point at a directory or directly at the output file.
    if out_dir.endswith(".txt"):
        out_path = out_dir
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
