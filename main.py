"""Copy the finished entry image into the grader output directory.

Standard library only: the grading Python has no PIL, so the PNG ships
in the repository and this script just copies its bytes unchanged.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    # Byte-identical copy every run: no re-encoding, no metadata churn.
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)


if __name__ == "__main__":
    main()
