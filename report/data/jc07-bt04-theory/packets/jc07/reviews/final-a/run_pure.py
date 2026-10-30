"""Replay frozen pure checks, routing their two saved outputs to this review.

The original program bytes and __file__ remain unchanged. Only the explicit
Path.write_text destinations used by the two source checks are redirected.
"""
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUTS = {
    ROOT / "checks/source-bounds.json": HERE / "source-bounds.json",
    ROOT / "checks/exact-row-slacks.json": HERE / "exact-row-slacks.json",
}
original_write_text = Path.write_text


def redirected_write_text(path, data, *args, **kwargs):
    destination = OUTPUTS.get(path.resolve())
    if destination is None:
        raise RuntimeError(f"Unexpected checker write: {path}")
    return original_write_text(destination, data, *args, **kwargs)


Path.write_text = redirected_write_text
runpy.run_path(str(ROOT / sys.argv[1]), run_name="__main__")
