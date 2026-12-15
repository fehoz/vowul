"""vowul: compact log utility for jsonl tail (python)"""
import sys

def run(args: list[str]) -> int:
    print("vowul: jsonl-tail ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
