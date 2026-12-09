"""Famous Last Words Before Prod Breaks: one line, written to /output/entry.txt."""

import os

LINE = (
    "My context window's full, so I forgot the rollback plan, the backup, "
    "and what this table does — 99% sure it's safe to drop in prod."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
