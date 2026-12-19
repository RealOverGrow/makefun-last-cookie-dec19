# Guarding It From Myself - a one-line excuse for the last Christmas cookie.
import os

LINE = (
    "Sorry, I ate the last cookie while guarding it from myself, "
    "then paid Mia two candy canes to keep quiet."
)


def main():
    # Gate: entry.txt is UTF-8 text of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
