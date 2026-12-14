# Loaf crown redo entrypoint.
import os
import shutil
import struct

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "loaf.png")


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    return struct.unpack(">II", head[16:24])


def check_source():
    width, height = png_size(SOURCE)
    if (width, height) != (1024, 1024):
        raise ValueError("image must be 1024 by 1024")
    if os.path.getsize(SOURCE) > 1048576:
        raise ValueError("image over 1 MiB")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    check_source()
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(target, os.path.getsize(target))


if __name__ == "__main__":
    main()
