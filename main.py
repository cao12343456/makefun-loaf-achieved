"""Copy the sourdough robot entry image to /output/entry.png."""

import os
import shutil


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(src, os.path.join(output_dir(), "entry.png"))


if __name__ == "__main__":
    main()
