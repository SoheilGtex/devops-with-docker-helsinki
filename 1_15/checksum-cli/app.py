import hashlib
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit("Usage: checksum-cli <file>")

with Path(sys.argv[1]).open("rb") as file:
    print(hashlib.file_digest(file, "sha256").hexdigest())
