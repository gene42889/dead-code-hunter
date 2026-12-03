import argparse
import json
import sys
from dead_code_hunter.scanner import scan_codebase


def main():
    parser = argparse.ArgumentParser(
        description="Unearth unused functions, classes, and imports across your Python codebase instantly."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to the Python project directory to scan (default: current directory)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results in JSON format"
    )

    args = parser.parse_args()

    results = scan_codebase(args.path)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        total_dead = 0
        print(f"Scanning {args.path} for dead code...")
        print("=" * 60)
        for filepath, items in results.items():
            print(f"\nFile: {filepath}")
            for item in items:
                total_dead += 1
                print(f"  [-] Line {item['lineno']}: Unused {item['type']} '{item['name']}'")

        print("=" * 60)
        if total_dead > 0:
            print(f"Found {total_dead} potential dead code definitions.")
            sys.exit(1)
        else:
            print("No dead code found! Pristine codebase.")
            sys.exit(0)


if __name__ == "__main__":
    main()
