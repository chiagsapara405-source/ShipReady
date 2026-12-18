from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

def zip_folder(source: Path, destination: Path, archive_root: str):
    if destination.exists():
        destination.unlink()
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                zf.write(path, Path(archive_root) / path.relative_to(source))

zip_folder(ROOT / "packages" / "complete", DIST / "ShipReady-Complete-Package.zip", "ShipReady-Complete-Package")
zip_folder(ROOT / "packages" / "core", DIST / "ShipReady-Core-Skill.zip", "ShipReady-Core-Skill")
print("Built:", DIST / "ShipReady-Complete-Package.zip")
print("Built:", DIST / "ShipReady-Core-Skill.zip")
