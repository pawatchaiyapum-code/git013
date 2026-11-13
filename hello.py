#!/usr/bin/env python3
"""hello.py - สคริปต์ทักทายสำหรับฝึก git"""

import sys


def greet(name: str = "World") -> str:
    return f"Hello, {name}!"


def main() -> int:
    name = sys.argv[1] if len(sys.argv) > 1 else "World"
    print(greet(name))
    print(f"Running on Python {sys.version.split()[0]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
