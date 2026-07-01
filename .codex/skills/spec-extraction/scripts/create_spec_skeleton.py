from __future__ import annotations

import argparse
import shutil
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = SKILL_ROOT / "assets" / "templates"


def copy_templates(root: Path, *, force: bool) -> list[Path]:
    """Copy spec templates into a repository.

    Args:
        root (Path): Repository root.
        force (bool): Whether to overwrite existing files.

    Returns:
        list[Path]: Paths written relative to the repository root.
    """
    spec_root = root / "docs" / "spec"
    written: list[Path] = []
    for source in sorted(TEMPLATE_ROOT.rglob("*")):
        if not source.is_file():
            continue
        relative = source.relative_to(TEMPLATE_ROOT)
        destination = spec_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and not force:
            continue
        shutil.copyfile(source, destination)
        written.append(destination.relative_to(root))
    (spec_root / "contracts" / "generated").mkdir(parents=True, exist_ok=True)
    return written


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns:
        argparse.Namespace: Parsed arguments.
    """
    parser = argparse.ArgumentParser(
        description="Create a docs/spec skeleton from spec-extraction templates."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root. Defaults to current directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files.",
    )
    return parser.parse_args()


def main() -> int:
    """Run the skeleton creation command.

    Returns:
        int: Process exit code.
    """
    args = parse_args()
    root = Path(args.root).resolve()
    written = copy_templates(root, force=args.force)
    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
