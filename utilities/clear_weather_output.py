"""
Delete previously synced weather JSONL output files before a fresh run.
Usage: python clear_weather_output.py [directory]
Default directory: output
"""
from pathlib import Path
import sys


def clear_weather_output(directory: str) -> None:
    output_dir = Path(directory)
    patterns = ("weather*.json", "weather*.jsonl")
    deleted = 0

    for pattern in patterns:
        for path in output_dir.glob(pattern):
            if path.is_file():
                path.unlink()
                deleted += 1
                print(f"clear_weather_output: deleted {path}", flush=True)

    print(f"clear_weather_output: removed {deleted} file(s)", flush=True)


if __name__ == "__main__":
    directory = sys.argv[1] if len(sys.argv) > 1 else "output"
    clear_weather_output(directory)
