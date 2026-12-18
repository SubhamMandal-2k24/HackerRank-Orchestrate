"""Build code.zip or chat_transcript.zip at the repository root.
  python code/tools/package.py code
  python code/tools/package.py transcript
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"
KEY = re.compile(r"AQ\.[A-Za-z0-9_\-]{20,}|AIza[0-9A-Za-z_\-]{20,}")
SKIP_DIRS = {"__pycache__", ".cache"}
REQUIRED = ["README.md", "run.py", "evaluate.py", "requirements.txt", "evaluation/evaluation.md",
            "evaluation/usage_report.md", "evaluation/ledger/final.jsonl"]


def keep(path):
    parts = path.relative_to(CODE).parts
    if any(p in SKIP_DIRS for p in parts) or path.suffix == ".pyc" or path.name == ".env":
        return False
    if parts[0] == "evaluation" and len(parts) > 2 and parts[1] == "ledger" and path.name != "final.jsonl":
        return False
    return True


def fail(msg, *remove):
    for p in remove:
        Path(p).unlink(missing_ok=True)
    sys.exit("STOPPED: " + msg)


def build_code():
    out = ROOT / "code.zip"
    out.unlink(missing_ok=True)
    names, hits = [], []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(CODE.rglob("*")):
            if p.is_file() and keep(p):
                data = p.read_bytes()
                if KEY.search(data.decode("utf-8", "ignore")):
                    hits.append(str(p))
                rel = p.relative_to(CODE).as_posix()
                z.write(p, rel)
                names.append(rel)
    if hits:
        fail(f"possible API key found in {hits}", out)
    missing = [r for r in REQUIRED if r not in names]
    traces = sum(1 for n in names if n.startswith("evaluation/traces/"))
    print(f"code.zip: {len(names)} files, {traces} trace files, {out.stat().st_size // 1024} KB")
    if missing:
        print("MISSING required files:", missing)
    if traces != 500:
        print(f"WARNING: expected 500 trace files, found {traces}")


def build_transcript():
    trace_dir, log = ROOT / "agent-trace", ROOT / "log.txt"
    if not log.exists():
        fail("log.txt not found next to AGENTS.md")
    files = [p for p in trace_dir.rglob("*") if p.is_file()] if trace_dir.exists() else []
    if not files:
        fail("agent-trace/ is empty; put the chat export in agent-trace/claude-chat/")
    for p in [log] + files:
        if KEY.search(p.read_bytes().decode("utf-8", "ignore")):
            fail(f"possible API key in {p}")
    if b"\r\n" in log.read_bytes():
        print("NOTE: log.txt has CRLF line endings; AGENTS.md asks for LF (in VS Code click CRLF at the bottom right, choose LF)")
    inner, outer = ROOT / "agent-trace.zip", ROOT / "chat_transcript.zip"
    inner.unlink(missing_ok=True)
    outer.unlink(missing_ok=True)
    with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, "agent-trace/" + p.relative_to(trace_dir).as_posix())
    with zipfile.ZipFile(outer, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(log, "log.txt")
        z.write(inner, "agent-trace.zip")
    print("chat_transcript.zip contains:", zipfile.ZipFile(outer).namelist())


if __name__ == "__main__":
    {"code": build_code, "transcript": build_transcript}[sys.argv[1]]()