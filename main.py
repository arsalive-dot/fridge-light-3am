import os

LINE = (
    "3 a.m., cold roast chicken leg in one fist: "
    "'just checking it's still good.' You'll blame the cat at breakfast; "
    "it can't open me, yet somehow it used a napkin."
)


def main():
    assert 1 <= len(LINE) <= 160, "entry line must fit the 160-character cap"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
