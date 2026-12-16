import os

TEXT = (
    "I filed that TODO at 11:58 p.m. on February 29, 2024, so it only "
    "comes due every four years. I'm not late; I'm early for 2028."
)


def main():
    assert 1 <= len(TEXT) <= 200
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
