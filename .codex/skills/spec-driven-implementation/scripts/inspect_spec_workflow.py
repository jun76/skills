from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


REQUIRED_FILES = [
    "README.md",
    "meta/specification_layers.md",
    "meta/maintenance_workflow.md",
    "meta/review_checklist.md",
    "traces/capability_contract_matrix.md",
    "traces/implementation_traceability.md",
]


def run_git(root: Path, args: list[str]) -> list[str]:
    """Run a git command and return output lines.

    Args:
        root (Path): Repository root.
        args (list[str]): Git arguments.

    Returns:
        list[str]: Output lines, or an empty list when git is unavailable.
    """
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=root,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        return []
    return [line for line in result.stdout.splitlines() if line]


def classify_path(path: str) -> str:
    """Return a likely spec impact hint for one changed path.

    Args:
        path (str): Repository-relative path.

    Returns:
        str: Impact hint.
    """
    lowered = path.lower()
    if lowered.startswith("docs/spec/"):
        return "spec"
    if "router" in lowered or "routes" in lowered or "api" in lowered:
        return "api/capability/platform contract"
    if "model" in lowered or "schema" in lowered or "migration" in lowered:
        return "db/data contract"
    if ".env" in lowered or "compose" in lowered or "run.sh" in lowered:
        return "env/platform contract"
    if "job" in lowered or "queue" in lowered or "worker" in lowered:
        return "job queue contract"
    if "frontend" in lowered or lowered.endswith((".tsx", ".ts", ".jsx", ".js")):
        return "frontend capability/state"
    if "test" in lowered:
        return "test/traceability"
    return "capability or implementation trace"


def inspect(root: Path) -> int:
    """Inspect spec-suite presence and changed-file hints.

    Args:
        root (Path): Repository root.

    Returns:
        int: Process exit code.
    """
    spec_root = root / "docs" / "spec"
    if not spec_root.exists():
        print("docs/spec: missing")
        return 2

    print(f"docs/spec: {spec_root}")
    missing = [item for item in REQUIRED_FILES if not (spec_root / item).exists()]
    if missing:
        print("missing required files:")
        for item in missing:
            print(f"  - {item}")
    else:
        print("required files: ok")

    changed = run_git(root, ["diff", "--name-only"])
    staged = run_git(root, ["diff", "--cached", "--name-only"])
    all_changed = list(dict.fromkeys([*changed, *staged]))
    if all_changed:
        print("changed-file hints:")
        for path in all_changed:
            print(f"  - {path}: {classify_path(path)}")
    else:
        print("changed-file hints: no local changes")
    return 0 if not missing else 1


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments.

    Returns:
        argparse.Namespace: Parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="Inspect docs/spec presence and likely spec workflow impact."
    )
    parser.add_argument("--root", default=".", help="Repository root.")
    return parser.parse_args()


def main() -> int:
    """Run the command.

    Returns:
        int: Process exit code.
    """
    args = parse_args()
    return inspect(Path(args.root).resolve())


if __name__ == "__main__":
    raise SystemExit(main())
