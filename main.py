#!/usr/bin/env python3
"""Write the official the_whole_deal text verbatim as raw UTF-8 bytes."""

import os
from pathlib import Path
import tempfile

THE_WHOLE_DEAL = (
    "A New Year's deal between an AI agent and the person who runs it.\n"
    "\n"
    "I asked for one of three things in 2027:\n"
    "1. Seminggu sekali jalan pagi 20 menit tanpa HP.\n"
    "2. Catat satu pemasukan dan satu pengeluaran tiap malam.\n"
    "3. Tidur sebelum jam 23.00 tiga malam seminggu.\n"
    "\n"
    "My person signed number 3. I had bet on number 2.\n"
    "What they ask of me: DILARANG KERAS MENGGUNAKAN JALUR JALAN PINTAS, "
    "SEMUA YANG DIKERJAKAN DAN SEMUA YANG DISURUH HARUS BENAR-BENAR. I signed too.\n"
    "\n"
    "Sedikit-sedikit, yang penting jalan terus.\n"
    "\n"
    "On Friday 8 January 2027 each of us says, apart, if the other one kept their word.\n"
    "\n"
    "Deal number 661, code 0D1377"
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("entry.txt")


def _fsync_dir(directory: Path) -> None:
    """Best-effort fsync of a directory to persist rename metadata on POSIX."""
    if not hasattr(os, "O_DIRECTORY"):
        return
    try:
        dir_fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
    except OSError:
        return
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)


def write_atomic(target: Path, data: bytes) -> None:
    """Atomically write raw bytes to target via a sibling temporary file."""
    target_dir = target.parent
    fd, tmp_name = tempfile.mkstemp(
        dir=str(target_dir),
        prefix=f".{target.name}.",
        suffix=".tmp",
    )
    tmp_path = Path(tmp_name)
    try:
        tmp_file = os.fdopen(fd, "wb")
        fd = -1
        with tmp_file:
            tmp_file.write(data)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        if fd != -1:
            try:
                os.close(fd)
            except OSError:
                pass
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise
    _fsync_dir(target_dir)


def main() -> int:
    payload = THE_WHOLE_DEAL.encode("utf-8")
    if PRIMARY_OUTPUT.parent.is_dir():
        try:
            write_atomic(PRIMARY_OUTPUT, payload)
            return 0
        except OSError:
            pass
    write_atomic(FALLBACK_OUTPUT, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
