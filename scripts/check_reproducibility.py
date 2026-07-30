from __future__ import annotations

import json
import platform
import subprocess
import sys
from pathlib import Path


def git_sha() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


manifest = {
    "python": sys.version,
    "platform": platform.platform(),
    "git_sha": git_sha(),
}
path = Path("experiments/results/environment-manifest.json")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(path)
