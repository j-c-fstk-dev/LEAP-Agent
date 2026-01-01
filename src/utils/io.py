from pathlib import Path
from typing import BinaryIO

def ensure_dir(path: str) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)

def save_upload(file: BinaryIO, upload_dir: str, filename: str) -> str:
    ensure_dir(upload_dir)
    safe_name = filename.replace("/", "_").replace("\\", "_")
    out_path = Path(upload_dir) / safe_name
    with open(out_path, "wb") as f:
        f.write(file.read())
    return str(out_path)
