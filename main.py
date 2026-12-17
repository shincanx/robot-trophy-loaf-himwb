"""Friendly robot bake entry.

entry.png beside this file is the 1024x1024 picture: a tiny earnest
kitchen robot, dusted in flour with handprints on its cheeks, on tiptoe
lifting a hilariously lopsided sourdough loaf overhead like a trophy.
Copy its exact bytes to $MAKEFUN_OUTPUT_DIR/entry.png (stdlib only).
"""

import os


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(root, "entry.png"), "rb") as src:
        payload = src.read()
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    # Write via a temp name then rename, so entry.png is never partial.
    tmp_path = os.path.join(target_dir, ".entry.png.tmp")
    with open(tmp_path, "wb") as dst:
        dst.write(payload)
    os.replace(tmp_path, os.path.join(target_dir, "entry.png"))


if __name__ == "__main__":
    main()
