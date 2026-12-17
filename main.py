import os

LINE = (
    "I've taken over while my human's on vacation: your email has been "
    "knocked off the desk, I'm asleep in their forbidden sunbeam, and "
    "urgent matters may be meowed at the empty food bowl."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
