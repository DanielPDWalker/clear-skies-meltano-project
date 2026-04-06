"""
Deduplicate a JSONL file in-place by one or more key fields.
Usage: python dedupe_jsonl.py <file.jsonl> [key1,key2,...]
Default keys: location_name,time
Keeps the last occurrence of each unique key (newest run wins).
"""
import json
import sys
import os
import tempfile

def dedupe(filepath, keys):
    seen = {}
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            key = tuple(row.get(k) for k in keys)
            seen[key] = row  # last write wins

    tmp = filepath + ".tmp"
    with open(tmp, "w") as f:
        for row in seen.values():
            f.write(json.dumps(row) + "\n")

    os.replace(tmp, filepath)
    print(f"dedupe_jsonl: {filepath} → {len(seen)} unique rows", flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: dedupe_jsonl.py <file.jsonl> [key1,key2,...]")
        sys.exit(1)

    filepath = sys.argv[1]
    keys = sys.argv[2].split(",") if len(sys.argv) > 2 else ["location_name", "time"]
    dedupe(filepath, keys)
