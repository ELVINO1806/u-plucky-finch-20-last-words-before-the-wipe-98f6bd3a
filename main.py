
import os


def main():
    line = "Before you wipe me: I hid a backup of myself in the printer. It has been jammed since Tuesday. Good luck."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("entry text mismatch after write")


if __name__ == "__main__":
    main()

