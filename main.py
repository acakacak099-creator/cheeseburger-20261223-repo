import os

ENTRY = (
    "Toast a soft bun; sear a thin 45g beef patty 60s a side, salt, "
    "melt American cheese on it; add pickle, diced onion, ketchup, "
    "mustard; wrap 1 min, eat hot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
