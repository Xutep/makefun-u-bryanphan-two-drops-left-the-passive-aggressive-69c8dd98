import os

NOTE = (
    "Thank you for leaving two drops — technically not empty, "
    "practically a rumor. Your loophole dedication inspires us all; "
    "please brew a fresh pot."
)


def main():
    assert 1 <= len(NOTE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
