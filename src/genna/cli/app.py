import sys

from .commands import stats


def main() -> int:
    """Точка входа CLI."""
    if len(sys.argv) < 2:
        print("Usage: python -m genna <command> [args]", file=sys.stderr)
        print("Commands: stats", file=sys.stderr)
        return 1

    command = sys.argv[1]
    args = sys.argv[2:]

    if command == "stats":
        return stats.run(args)
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        print("Available commands: stats", file=sys.stderr)
        return 1