"""Bounded log transport for the five existing Discopt control artifacts."""
from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import stat
import tarfile
import zlib

ORIGINAL_RUN_ID = "40644002760"
FILES = ("run.json", "results.jsonl", "report.md", "summary.json", "instances.csv")
MANIFEST_NAME = "manifest.json"
PREFIX = "MINLP_ARTIFACT_RECOVERY_V1_"
MAX_ORIGINAL_BYTES = 64 * 1024 * 1024
MAX_RECEIPT_BYTES = 1024 * 1024
MAX_ENCODED_BYTES = 8 * 1024 * 1024
MAX_MANIFEST_BYTES = 6 * MAX_RECEIPT_BYTES + 65536
MAX_TAR_BYTES = MAX_ORIGINAL_BYTES + MAX_MANIFEST_BYTES + 16384
CHUNK_BYTES = 12000


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _json(value: object) -> bytes:
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")


def _run_id(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[1-9][0-9]*", value) or value == ORIGINAL_RUN_ID:
        raise ValueError("invalid recovery workflow run ID")
    return value


def _regular_bytes(path: Path, limit: int) -> bytes:
    observed = path.lstat()
    if not stat.S_ISREG(observed.st_mode) or observed.st_size > limit:
        raise ValueError(f"not a bounded regular file: {path.name}")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    after = path.stat()
    if len(data) > limit or (observed.st_size, observed.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError(f"staged file changed or exceeded cap: {path.name}")
    return data


def _tar(files: dict[str, bytes], manifest: bytes) -> bytes:
    result = io.BytesIO()
    with tarfile.open(fileobj=result, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for name in (*FILES, MANIFEST_NAME):
            data = manifest if name == MANIFEST_NAME else files[name]
            info = tarfile.TarInfo(name)
            info.size, info.mtime, info.mode = len(data), 0, 0o644
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            archive.addfile(info, io.BytesIO(data))
    return result.getvalue()


def _encode(stage: Path, recovery_run_id: str) -> str:
    recovery_run_id = _run_id(recovery_run_id)
    files = {}
    remaining = MAX_ORIGINAL_BYTES
    for name in FILES:
        data = _regular_bytes(stage / "original" / name, remaining)
        remaining -= len(data)
        files[name] = data
    receipt = _regular_bytes(stage / "recovery-receipt.json", MAX_RECEIPT_BYTES)
    receipt_text = receipt.decode("utf-8")
    manifest = _json({
        "format": 1, "original_run_id": ORIGINAL_RUN_ID, "recovery_run_id": recovery_run_id,
        "files": {name: {"bytes": len(data), "sha256": _sha(data)} for name, data in files.items()},
        "recovery_receipt_utf8": receipt_text, "recovery_receipt_sha256": _sha(receipt),
    })
    if len(manifest) > MAX_MANIFEST_BYTES:
        raise ValueError("manifest cap exceeded")
    raw = _tar(files, manifest)
    compressed = gzip.compress(raw, compresslevel=6, mtime=0)
    encoded = base64.b64encode(compressed).decode("ascii")
    if len(raw) > MAX_TAR_BYTES or len(encoded) > MAX_ENCODED_BYTES:
        raise ValueError("log transport size cap exceeded")
    chunks = [encoded[pos:pos + CHUNK_BYTES] for pos in range(0, len(encoded), CHUNK_BYTES)]
    header = {"format": 1, "original_run_id": ORIGINAL_RUN_ID, "recovery_run_id": recovery_run_id,
              "chunks": len(chunks), "encoded_bytes": len(encoded), "gzip_bytes": len(compressed),
              "gzip_sha256": _sha(compressed), "tar_bytes": len(raw)}
    lines = [PREFIX + "BEGIN " + _json(header).decode().strip()]
    lines.extend(f"{PREFIX}CHUNK {number}/{len(chunks)} {chunk}" for number, chunk in enumerate(chunks, 1))
    lines.append(PREFIX + "END " + header["gzip_sha256"])
    return "\n".join(lines)


def emit_bundle(stage: Path, recovery_run_id: str) -> str:
    """Print complete framing only after every size and source-file check passes."""
    try:
        framed = _encode(Path(stage), recovery_run_id)
    except (OSError, ValueError, UnicodeError) as exc:
        print(PREFIX + "FAILURE " + json.dumps({"error": str(exc)}), flush=True)
        raise ValueError(f"log artifact export failed: {exc}") from exc
    print(framed, flush=True)
    return framed


_TIMESTAMP = r"\ufeff?[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z[ ]+"
_LOG_PREFIX = re.compile(r"^(?:(?:[^\t\r\n]+\t){2})?" + _TIMESTAMP)


def _frame_line(line: str) -> str | None:
    if line.startswith(PREFIX):
        return line
    match = _LOG_PREFIX.match(line)
    if match and line[match.end():].startswith(PREFIX):
        return line[match.end():]
    return None


def decode_log(text: str, destination: Path, expected_recovery_run_id: str) -> dict:
    """Validate fixed names and byte hashes before writing a new destination."""
    if len(text.encode("utf-8")) > 32 * 1024 * 1024:
        raise ValueError("log text exceeds 32MiB cap")
    expected_recovery_run_id = _run_id(expected_recovery_run_id)
    header, chunks, ended = None, [], False
    for line in text.splitlines():
        framed = _frame_line(line)
        if framed is None:
            continue
        kind, _, value = framed[len(PREFIX):].partition(" ")
        if kind == "FAILURE":
            raise ValueError("export reported a failure")
        if kind == "BEGIN":
            if header is not None:
                raise ValueError("duplicate bundle frame")
            header = json.loads(value)
            required = {"format", "original_run_id", "recovery_run_id", "chunks", "encoded_bytes",
                        "gzip_bytes", "gzip_sha256", "tar_bytes"}
            if not isinstance(header, dict) or set(header) != required:
                raise ValueError("unexpected bundle header")
            if (type(header["format"]) is not int or header["format"] != 1 or header["original_run_id"] != ORIGINAL_RUN_ID
                    or header["recovery_run_id"] != expected_recovery_run_id):
                raise ValueError("bundle identity differs")
            limits = {"chunks": (MAX_ENCODED_BYTES + CHUNK_BYTES - 1) // CHUNK_BYTES,
                      "encoded_bytes": MAX_ENCODED_BYTES, "gzip_bytes": MAX_ENCODED_BYTES,
                      "tar_bytes": MAX_TAR_BYTES}
            if any(type(header[key]) is not int or not 0 < header[key] <= limit for key, limit in limits.items()):
                raise ValueError("bundle size/count cap exceeded")
            if not isinstance(header["gzip_sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", header["gzip_sha256"]):
                raise ValueError("invalid bundle hash")
        elif kind == "CHUNK":
            match = re.fullmatch(r"([1-9][0-9]*)/([1-9][0-9]*) ([A-Za-z0-9+/=]+)", value)
            if header is None or ended or not match:
                raise ValueError("chunk outside bundle or malformed")
            number, total, payload = int(match[1]), int(match[2]), match[3]
            if number != len(chunks) + 1 or total != header["chunks"] or number > total or len(payload) > CHUNK_BYTES:
                raise ValueError("missing, duplicate or oversized chunk")
            chunks.append(payload)
        elif kind == "END":
            if header is None or ended or value != header["gzip_sha256"] or len(chunks) != header["chunks"]:
                raise ValueError("incomplete or duplicate bundle end")
            ended = True
        else:
            raise ValueError("unknown transport frame")
    if header is None or not ended:
        raise ValueError("missing or incomplete bundle")
    encoded = "".join(chunks)
    if len(encoded) != header["encoded_bytes"]:
        raise ValueError("encoded length differs")
    compressed = base64.b64decode(encoded, validate=True)
    if len(compressed) != header["gzip_bytes"] or _sha(compressed) != header["gzip_sha256"]:
        raise ValueError("compressed length/hash differs")
    inflater = zlib.decompressobj(16 + zlib.MAX_WBITS)
    raw = inflater.decompress(compressed, MAX_TAR_BYTES + 1)
    if len(raw) > MAX_TAR_BYTES or not inflater.eof or inflater.unused_data or inflater.unconsumed_tail:
        raise ValueError("oversized, incomplete or concatenated gzip stream")
    if len(raw) != header["tar_bytes"]:
        raise ValueError("archive length differs")
    contents = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
        for member in archive:
            if member.name not in (*FILES, MANIFEST_NAME) or member.name in contents or not member.isfile():
                raise ValueError("unexpected, duplicate or nonregular archive member")
            limit = MAX_MANIFEST_BYTES if member.name == MANIFEST_NAME else MAX_ORIGINAL_BYTES
            if not 0 <= member.size <= limit:
                raise ValueError("archive member exceeds cap")
            contents[member.name] = archive.extractfile(member).read(limit + 1)
    if set(contents) != {*FILES, MANIFEST_NAME}:
        raise ValueError("archive files are incomplete")
    if sum(len(contents[name]) for name in FILES) > MAX_ORIGINAL_BYTES:
        raise ValueError("original-file total cap exceeded")
    if _tar(contents, contents[MANIFEST_NAME]) != raw:
        raise ValueError("archive is not the fixed canonical representation")
    manifest = json.loads(contents[MANIFEST_NAME])
    expected_keys = {"format", "original_run_id", "recovery_run_id", "files",
                     "recovery_receipt_utf8", "recovery_receipt_sha256"}
    if (not isinstance(manifest, dict) or set(manifest) != expected_keys
            or type(manifest["format"]) is not int or manifest["format"] != 1
            or manifest["original_run_id"] != ORIGINAL_RUN_ID
            or manifest["recovery_run_id"] != expected_recovery_run_id or set(manifest["files"]) != set(FILES)):
        raise ValueError("manifest identity or names differ")
    for name in FILES:
        if manifest["files"][name] != {"bytes": len(contents[name]), "sha256": _sha(contents[name])}:
            raise ValueError("original-file byte hash/size differs")
    receipt = manifest["recovery_receipt_utf8"].encode("utf-8")
    if len(receipt) > MAX_RECEIPT_BYTES or _sha(receipt) != manifest["recovery_receipt_sha256"]:
        raise ValueError("recovery receipt byte hash/size differs")
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    originals = destination / "original"
    originals.mkdir()
    for name in FILES:
        (originals / name).write_bytes(contents[name])
    (destination / "recovery-receipt.json").write_bytes(receipt)
    (destination / "log-transport-manifest.json").write_bytes(contents[MANIFEST_NAME])
    result = {"original_run_id": ORIGINAL_RUN_ID, "recovery_run_id": expected_recovery_run_id,
              "gzip_sha256": header["gzip_sha256"], "files": manifest["files"], "validated": True}
    (destination / "log-transport-decode-receipt.json").write_bytes(_json(result))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--recovery-run-id", required=True)
    args = parser.parse_args()
    if args.log.stat().st_size > 32 * 1024 * 1024:
        parser.error("log file exceeds 32MiB cap")
    print(json.dumps(decode_log(args.log.read_text(), args.destination, args.recovery_run_id), indent=2))
