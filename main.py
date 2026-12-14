import os

LINE = (
    "Sorry, I dreamed I got up, showered, and commuted "
    "\u2014 my brain clocked me in, so my body took comp time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
