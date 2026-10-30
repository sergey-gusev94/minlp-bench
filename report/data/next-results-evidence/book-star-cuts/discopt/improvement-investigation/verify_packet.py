"""Verify this research packet's exact file and independent-review bindings."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    path = ROOT / "candidate-manifest.json"
    manifest = json.loads(path.read_text())
    for name, expected in manifest["files"].items():
        assert digest(ROOT / name) == expected, name
    seal_path = ROOT / "seal.json"
    if not seal_path.exists():
        print(f"PASS: {len(manifest['files'])} candidate files; not yet sealed")
        return
    seal = json.loads(seal_path.read_text())
    assert seal["candidate_manifest_sha256"] == digest(path)
    assert seal["production_qualified"] is False
    assert seal["benchmark_dispatch_authority"] is False
    assert len(seal["independent_complete_reviews"]) == 2
    identities = set()
    for review in seal["independent_complete_reviews"]:
        assert digest(ROOT / review["path"]) == review["sha256"]
        identities.add(review["identity"])
        assert review["candidate_manifest_sha256"] == digest(path)
        assert review["accepted_for_scoped_research_disposition"] is True
    assert len(identities) == 2
    for name, expected in seal["review_artifacts"].items():
        assert digest(ROOT / name) == expected, name
    print(f"PASS: {len(manifest['files'])} candidate files and two complete independent reviews")


if __name__ == "__main__":
    main()
