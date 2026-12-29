"""Makes dist/job-search.zip, the download for apps that take a skill as an upload: python package.py"""
import zipfile
from pathlib import Path

root = Path(__file__).parent
skill = root / "skills" / "job-search"
target = root / "dist" / "job-search.zip"
target.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
    for path in sorted(skill.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            out.write(path, path.relative_to(skill.parent).as_posix())
print(target, target.stat().st_size, "bytes")
