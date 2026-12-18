"""Dump schemas and sample rows of every dataset file, so the overview can be reviewed quickly."""
import os
import sqlite3
import sys

DATASET = "dataset"
MAX_CELL = 160
SAMPLE_ROWS = 3


def clip(value):
    text = str(value)
    return text if len(text) <= MAX_CELL else text[:MAX_CELL] + "..."


def dump_sqlite(path, out):
    out.write(f"\n===== {os.path.basename(path)} =====\n")
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    tables = cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
    ).fetchall()
    for (name,) in tables:
        count = cur.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
        cols = cur.execute(f'PRAGMA table_info("{name}")').fetchall()
        out.write(f"\n-- table {name} ({count} rows)\n")
        out.write("columns: " + ", ".join(f"{c[1]} {c[2]}" for c in cols) + "\n")
        rows = cur.execute(f'SELECT * FROM "{name}" LIMIT {SAMPLE_ROWS}').fetchall()
        for row in rows:
            out.write("  " + " | ".join(clip(v) for v in row) + "\n")
    conn.close()


def dump_csv_head(path, out, lines=3):
    out.write(f"\n===== {os.path.basename(path)} =====\n")
    with open(path, encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f):
            if i >= lines:
                break
            out.write(clip(line.rstrip("\n")) + "\n")


def dump_dir(path, out):
    out.write(f"\n===== {os.path.basename(path)}/ =====\n")
    names = sorted(os.listdir(path))
    out.write(f"{len(names)} entries; first 8: {names[:8]}\n")
    exts = {}
    for n in names:
        exts[os.path.splitext(n)[1]] = exts.get(os.path.splitext(n)[1], 0) + 1
    out.write(f"extensions: {exts}\n")


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "dataset_overview.txt"
    with open(target, "w", encoding="utf-8") as out:
        for name in sorted(os.listdir(DATASET)):
            path = os.path.join(DATASET, name)
            if name.endswith(".sqlite"):
                dump_sqlite(path, out)
            elif name.endswith(".csv"):
                dump_csv_head(path, out)
            elif os.path.isdir(path):
                dump_dir(path, out)
    print(f"Wrote {target}")


if __name__ == "__main__":
    main()