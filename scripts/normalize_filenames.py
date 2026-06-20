#!/usr/bin/env python3

import argparse
import re
from pathlib import Path
from typing import Optional, Tuple


def normalize_stem(value: str) -> str:
    value = value.strip().lower()
    value = value.replace("_", "-")
    value = re.sub(r"\s+", "-", value)
    value = re.sub(r"[()]+", "", value)
    value = re.sub(r"[^0-9a-z\u4e00-\u9fff\-]+", "-", value)
    value = re.sub(r"-{2,}", "-", value)
    return value.strip("-") or "file"


def rename_file(path: Path) -> Optional[Tuple[Path, Path]]:
    new_name = normalize_stem(path.stem) + path.suffix.lower()
    new_path = path.with_name(new_name)
    if new_path == path:
        return None
    if new_path.exists():
        raise FileExistsError(f"target exists: {new_path}")
    path.rename(new_path)
    return path, new_path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--recursive", action="store_true")
    args = parser.parse_args()

    changed = 0
    for raw in args.paths:
        path = Path(raw)
        if path.is_dir():
            iterator = path.rglob("*") if args.recursive else path.iterdir()
            for child in sorted(iterator):
                if child.is_file():
                    result = rename_file(child)
                    if result:
                        old, new = result
                        print(f"{old} -> {new}")
                        changed += 1
        elif path.is_file():
            result = rename_file(path)
            if result:
                old, new = result
                print(f"{old} -> {new}")
                changed += 1
    print(f"renamed={changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
