import base64
import gzip
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tarfile

import pytest


SPEC = importlib.util.spec_from_file_location("artifact_log_bundle", Path(__file__).parents[1] / "tools/artifact_log_bundle.py")
bundle = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bundle)


@pytest.fixture
def stage(tmp_path):
    stage = tmp_path / "stage"
    (stage / "original").mkdir(parents=True)
    for index, name in enumerate(bundle.FILES):
        (stage / "original" / name).write_bytes(bytes(range(256)) * (index + 1))
    (stage / "recovery-receipt.json").write_bytes(b'{"unchanged": "original metadata"}\n')
    return stage


def test_roundtrip_deterministic_bytes_and_github_prefix(stage, tmp_path, capsys):
    first = bundle.emit_bundle(stage, "12345")
    assert bundle.emit_bundle(stage, "12345") == first
    prefixed = "\n".join("artifact-recovery\tCopy and hash\t2026-10-28T07:14:32.123Z " + line for line in first.splitlines())
    dest = tmp_path / "decoded"
    result = bundle.decode_log(prefixed, dest, "12345")
    assert result["validated"]
    for name in bundle.FILES:
        assert (dest / "original" / name).read_bytes() == (stage / "original" / name).read_bytes()
    assert (dest / "recovery-receipt.json").read_bytes() == (stage / "recovery-receipt.json").read_bytes()
    with pytest.raises(FileExistsError):
        bundle.decode_log(first, dest, "12345")


@pytest.mark.parametrize("damage", ["missing", "duplicate", "tamper", "wrong_id", "missing_end"])
def test_rejects_damaged_frames_before_writing(stage, tmp_path, damage):
    lines = bundle._encode(stage, "12345").splitlines()
    if damage == "missing":
        lines.pop(1)
    elif damage == "duplicate":
        lines.insert(2, lines[1])
    elif damage == "tamper":
        lines[1] = lines[1][:-1] + ("A" if lines[1][-1] != "A" else "B")
    elif damage == "wrong_id":
        lines[0] = lines[0].replace('"recovery_run_id":"12345"', '"recovery_run_id":"99999"')
    else:
        lines.pop()
    destination = tmp_path / "rejected"
    with pytest.raises(ValueError):
        bundle.decode_log("\n".join(lines), destination, "12345")
    assert not destination.exists()


def test_caps_and_symlinks_fail_explicitly(stage, monkeypatch, capsys):
    monkeypatch.setattr(bundle, "MAX_ORIGINAL_BYTES", 1)
    with pytest.raises(ValueError):
        bundle.emit_bundle(stage, "12345")
    assert bundle.PREFIX + "FAILURE" in capsys.readouterr().out
    monkeypatch.setattr(bundle, "MAX_ORIGINAL_BYTES", 64 * 1024 * 1024)
    target = stage / "original" / "run.json"
    target.unlink()
    target.symlink_to(stage / "recovery-receipt.json")
    with pytest.raises(ValueError):
        bundle.emit_bundle(stage, "12345")


def test_duplicate_bundle_and_payload_cap_rejected(stage, tmp_path, monkeypatch):
    encoded = bundle._encode(stage, "12345")
    with pytest.raises(ValueError, match="duplicate"):
        bundle.decode_log(encoded + "\n" + encoded, tmp_path / "double", "12345")
    monkeypatch.setattr(bundle, "MAX_ENCODED_BYTES", 1)
    with pytest.raises(ValueError, match="cap"):
        bundle._encode(stage, "12345")


def _reframe(raw, header):
    compressed = gzip.compress(raw, mtime=0)
    payload = base64.b64encode(compressed).decode()
    header.update(chunks=1, encoded_bytes=len(payload), gzip_bytes=len(compressed),
                  gzip_sha256=hashlib.sha256(compressed).hexdigest(), tar_bytes=len(raw))
    return "\n".join([bundle.PREFIX + "BEGIN " + json.dumps(header),
                      bundle.PREFIX + "CHUNK 1/1 " + payload,
                      bundle.PREFIX + "END " + header["gzip_sha256"]])


@pytest.mark.parametrize("malicious", ["path", "symlink"])
def test_unexpected_archive_member_rejected_without_extract(stage, tmp_path, malicious):
    framed = bundle._encode(stage, "12345").splitlines()
    header = json.loads(framed[0].split(" ", 1)[1])
    raw = gzip.decompress(base64.b64decode("".join(line.split(" ", 2)[2] for line in framed[1:-1])))
    rewritten = io.BytesIO()
    with tarfile.open(fileobj=io.BytesIO(raw)) as source, tarfile.open(fileobj=rewritten, mode="w") as target:
        for member in source:
            content = source.extractfile(member).read()
            if member.name == "run.json":
                if malicious == "path":
                    member.name = "../evilx"
                else:
                    member.type, member.linkname, member.size = tarfile.SYMTYPE, "../evilx", 0
                    content = b""
            target.addfile(member, io.BytesIO(content))
    with pytest.raises(ValueError, match="unexpected.*nonregular"):
        bundle.decode_log(_reframe(rewritten.getvalue(), header), tmp_path / "unsafe", "12345")
    assert not (tmp_path / "unsafe").exists()


def test_decompression_cap_prevents_oversized_output(stage, tmp_path, monkeypatch):
    framed = bundle._encode(stage, "12345").splitlines()
    header = json.loads(framed[0].split(" ", 1)[1])
    header["tar_bytes"] = 1
    framed[0] = bundle.PREFIX + "BEGIN " + json.dumps(header)
    monkeypatch.setattr(bundle, "MAX_TAR_BYTES", 1000)
    with pytest.raises(ValueError, match="oversized"):
        bundle.decode_log("\n".join(framed), tmp_path / "oversized", "12345")
    assert not (tmp_path / "oversized").exists()
