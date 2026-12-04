import os

EXCUSE = (
    "Sorry I'm late; the wedding party mistook me for the groom, "
    "and I only got out after the first dance "
    "with the bride's grandmother."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
