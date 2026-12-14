import os
import shutil


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
