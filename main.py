import os

LINE = (
    "Please wipe your splashes while they're warm — left to harden into "
    "ancient relics, nobody's sandwich signed up for archaeology."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
