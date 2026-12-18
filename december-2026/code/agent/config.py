"""Locate the dataset and the writable folders, in a repository checkout and in an extracted code.zip.

PACKAGE_ROOT is the folder that contains agent/, tools/ and evaluation/. In the repository that is code/;
after unzipping code.zip it is the extraction folder.
The dataset is found through DATASET_DIR, or by looking next to the working directory and the package.
"""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
EVAL_DIR = PACKAGE_ROOT / "evaluation"
LEDGER_DIR = EVAL_DIR / "ledger"
TRACE_DIR = EVAL_DIR / "traces"
CACHE_DIR = Path(os.environ.get("LLM_CACHE_DIR", PACKAGE_ROOT / ".cache" / "llm"))


@lru_cache(maxsize=None)
def dataset_dir() -> Path:
    candidates = []
    env = os.environ.get("DATASET_DIR")
    if env:
        candidates.append(Path(env))
    candidates += [Path.cwd() / "dataset", PACKAGE_ROOT / "dataset",
                   PACKAGE_ROOT.parent / "dataset", PACKAGE_ROOT.parent.parent / "dataset"]
    for c in candidates:
        if (c / "ads.sqlite").exists():
            return c.resolve()
    raise FileNotFoundError(
        "Could not find the dataset folder (looked for ads.sqlite). "
        "Set DATASET_DIR to the folder that contains the .sqlite files, or run from the repository root.")