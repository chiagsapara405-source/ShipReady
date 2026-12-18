from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)


def zip_folder(source: Path, destination: Path, archive_root: str):
    if destination.exists():
        destination.unlink()
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                archive.write(path, Path(archive_root) / path.relative_to(source))


def zip_installer(destination: Path):
    if destination.exists():
        destination.unlink()
    files = [
        ROOT / "scripts" / "install_shipready.py",
        ROOT / "install" / "README.md",
        ROOT / "install" / "UNIVERSAL_INSTALL_PROMPT.md",
        ROOT / "docs" / "installation.md",
    ]
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            if not path.is_file():
                raise FileNotFoundError(f"Required installer package file is missing: {path}")
            archive.write(path, Path("ShipReady-Installer-Package") / path.relative_to(ROOT))


zip_folder(ROOT / "packages" / "complete", DIST / "ShipReady-Complete-Package.zip", "ShipReady-Complete-Package")
zip_folder(ROOT / "packages" / "core", DIST / "ShipReady-Core-Skill.zip", "ShipReady-Core-Skill")
zip_installer(DIST / "ShipReady-Installer-Package.zip")

for package in sorted(DIST.glob("*.zip")):
    with zipfile.ZipFile(package) as archive:
        bad_file = archive.testzip()
        if bad_file:
            raise RuntimeError(f"Package validation failed: {package.name}: {bad_file}")
    print("Built and validated:", package)
