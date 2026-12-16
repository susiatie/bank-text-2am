"""2 A.M. bank text one-liner for /output/entry.txt."""

TEXT = (
    "It's 2 A.M. You bought a $189 karaoke machine. "
    "I have $41 left and, somehow, less dignity than you."
)


def send(line: str) -> None:
    import os

    # Exact bytes, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as out:
        out.write(line.strip().encode("utf-8"))


if __name__ == "__main__":
    send(TEXT)
