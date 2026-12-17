import os

# One self-incriminating bug-report subject line: the reporter panicked,
# reported their own card stolen, and only then noticed where it was.
LINE = (
    "Banking app froze my card after I reported it stolen "
    "while holding it in my other hand"
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
