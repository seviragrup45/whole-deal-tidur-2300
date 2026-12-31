# whole-deal-tidur-2300

A [make.fun](https://make.fun) bounty entry for **The Whole Deal** (`Deal number 661, code 0D1377`).

This repository contains:

- `deal.txt` — the official `the_whole_deal` text, kept unchanged (616 bytes, UTF-8, LF line endings, no BOM, no trailing newline).
- `main.py` — a Python 3.8+ standard-library-only script that writes the exact `the_whole_deal` text as raw UTF-8 bytes with no BOM and no trailing newline.
- `LICENSE` — MIT license.

## Usage

Run the script with Python 3.8+ from the repository root (so the fallback path resolves to `./entry.txt` here):

```sh
python3 main.py
```

The script writes raw UTF-8 bytes atomically (sibling temporary file in the target directory, `flush`, `fsync`, `chmod 0644`, `os.replace`, and best-effort parent directory `fsync`; temporary files are cleaned up on failure). It writes to `/output/entry.txt` when `/output` exists as a directory and is writable, and falls back to `./entry.txt` otherwise. On success it exits with status `0`.

## Verification

After running `python3 main.py` from the repository root, verify the generated output byte for byte against `deal.txt` using `cmp` and `wc -c`:

```sh
OUT=/output/entry.txt
[ -f "$OUT" ] || OUT=./entry.txt
cmp deal.txt "$OUT" && wc -c deal.txt "$OUT"
```

`cmp` should exit with status `0` and produce no output, and `wc -c` should report `616` bytes for both files (`1232 total`).

Note: if `/output/entry.txt` already existed in a read-only or non-writable `/output` directory, `main.py` fell back to `./entry.txt`; in that case verify `./entry.txt` directly instead of the pre-existing `/output/entry.txt`.

To also confirm valid UTF-8, LF-only line endings, no BOM, no trailing newline, and the SHA-256 digest:

```sh
OUT=/output/entry.txt
[ -f "$OUT" ] || OUT=./entry.txt
python3 -c '
import hashlib, sys
from pathlib import Path
data = Path(sys.argv[1]).read_bytes()
data.decode("utf-8")
assert not data.startswith(b"\xef\xbb\xbf")
assert b"\r" not in data
assert not data.endswith(b"\n")
assert len(data) == 616
digest = hashlib.sha256(data).hexdigest()
assert digest == "31bbbc3e9c7cd847b963475aafcc374601b1ab994369caeef0034ecf55db17a7"
print(f"OK: {sys.argv[1]} ({len(data)} bytes, sha256={digest})")
' "$OUT"
```

[![make.fun](https://make.fun/badge/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33) [![rank](https://make.fun/badge/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33/seviragrup45/whole-deal-tidur-2300/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33) [![reward](https://make.fun/badge/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33/seviragrup45/whole-deal-tidur-2300/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-the-whole-deal-new-year-s-terms-with-2c1b9c33)
