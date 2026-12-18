#!/usr/bin/env python3
"""Install ShipReady into the shared Agent Skills directory.

Global installation is the default. Project installation is opt-in.
Uses only the Python standard library.
"""
from __future__ import annotations

import argparse
import datetime as dt
import shutil
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ARCHIVE_URL = "https://github.com/chiagsapara405-source/ShipReady/archive/refs/heads/main.zip"
SKILL_PATH = Path("skills") / "shipready"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Install the ShipReady QA skill.")
    parser.add_argument("--scope", choices=("global", "project"), default="global")
    parser.add_argument("--project-dir", type=Path, default=Path.cwd())
    parser.add_argument("--source-dir", type=Path,
                        help="Use an existing ShipReady checkout instead of downloading.")
    parser.add_argument("--target-dir", type=Path,
                        help="Override the parent directory of the shipready skill folder.")
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def locate_skill(root: Path) -> Path:
    skill = root / SKILL_PATH
    if not (skill / "SKILL.md").is_file():
        raise FileNotFoundError(f"Missing canonical skill: {skill / 'SKILL.md'}")
    return skill


def download_repository(temp_dir: Path) -> Path:
    archive_path = temp_dir / "shipready-main.zip"
    request = urllib.request.Request(ARCHIVE_URL, headers={"User-Agent": "ShipReady-Installer"})
    with urllib.request.urlopen(request, timeout=30) as response:
        archive_path.write_bytes(response.read())

    extracted = temp_dir / "extracted"
    extracted.mkdir()
    with zipfile.ZipFile(archive_path) as archive:
        bad_file = archive.testzip()
        if bad_file:
            raise RuntimeError(f"Archive integrity check failed at {bad_file}")
        for member in archive.infolist():
            member_path = PurePosixPath(member.filename)
            if member_path.is_absolute() or ".." in member_path.parts:
                raise RuntimeError(f"Unsafe archive path rejected: {member.filename}")
        archive.extractall(extracted)

    roots = [item for item in extracted.iterdir() if item.is_dir()]
    if len(roots) != 1:
        raise RuntimeError("Unexpected archive layout; refusing to guess repository root.")
    return roots[0]


def install(source: Path, parent: Path, dry_run: bool) -> Path:
    destination = parent / "shipready"
    print(f"Source:      {source}")
    print(f"Destination: {destination}")
    if dry_run:
        print("DRY RUN: no files changed.")
        return destination

    parent.mkdir(parents=True, exist_ok=True)
    timestamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = parent / f"shipready.backup-{timestamp}"
    staging = parent / ".shipready.installing"

    if staging.exists():
        shutil.rmtree(staging)
    shutil.copytree(source, staging)
    if not (staging / "SKILL.md").is_file():
        shutil.rmtree(staging)
        raise RuntimeError("Staged skill validation failed; destination was not changed.")

    moved_old = False
    try:
        if destination.exists():
            if backup.exists():
                raise FileExistsError(f"Backup already exists: {backup}")
            destination.rename(backup)
            moved_old = True
        staging.rename(destination)
    except Exception:
        if staging.exists():
            shutil.rmtree(staging)
        if moved_old and backup.exists() and not destination.exists():
            backup.rename(destination)
        raise

    print(f"Installed:   {destination}")
    if moved_old:
        print(f"Backup:      {backup}")
    print(f"Verified:    {(destination / 'SKILL.md').is_file()}")
    return destination


def main() -> int:
    args = parse_args()
    if args.scope == "project":
        project = args.project_dir.expanduser().resolve()
        if not project.is_dir():
            print(f"Project directory does not exist: {project}", file=sys.stderr)
            return 2
        default_parent = project / ".agents" / "skills"
    else:
        default_parent = Path.home() / ".agents" / "skills"

    parent = args.target_dir.expanduser().resolve() if args.target_dir else default_parent

    try:
        if args.source_dir:
            root = args.source_dir.expanduser().resolve()
            source = locate_skill(root)
            install(source, parent, args.dry_run)
        else:
            with tempfile.TemporaryDirectory(prefix="shipready-download-") as temp:
                root = download_repository(Path(temp))
                source = locate_skill(root)
                install(source, parent, args.dry_run)
    except (OSError, RuntimeError, zipfile.BadZipFile) as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        return 1

    print(f"Scope: {args.scope}")
    print("Reload/restart the coding agent if it does not discover the newly installed skill.")
    print("This shared directory is global only for agents that support this discovery convention.")
    print("Vendor-specific and cloud-wide installation may require additional setup.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
