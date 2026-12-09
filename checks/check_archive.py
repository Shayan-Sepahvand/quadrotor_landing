"""Static integrity and syntax validation; never import research scripts."""
import ast
import hashlib
import json
from pathlib import Path
import sys
import tokenize

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = json.loads((ROOT / "checks/source_sha256.json").read_text())
    failures = []
    for relative, expected in sorted(manifest.items()):
        path = ROOT / relative
        try:
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            if actual != expected:
                failures.append(f"{relative}: archived checksum differs")
            if path.suffix == ".py":
                with tokenize.open(path) as stream:
                    ast.parse(stream.read(), filename=relative)
        except (OSError, SyntaxError, UnicodeError) as exc:
            failures.append(f"{relative}: {exc}")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"PASS: {len(manifest)} archived files match; Python syntax checks passed.")
    print("No source scripts executed; no runtime or scientific validation performed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
