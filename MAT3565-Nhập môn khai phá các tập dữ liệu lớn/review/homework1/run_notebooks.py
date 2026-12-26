"""Chạy tuần tự năm notebook trong các kernel độc lập bằng Python hiện tại."""
from pathlib import Path
import os
import sys
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent


def main():
    os.environ["MPLBACKEND"] = "Agg"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
    (ROOT / "source" / "figures").mkdir(parents=True, exist_ok=True)
    paths = sorted((ROOT / "notebooks").glob("HW*.ipynb"))
    if len(paths) != 5:
        raise RuntimeError("Cần đủ 5 notebook HW01, HW03, HW04, HW06 và HW08.")
    for path in paths:
        book = nbformat.read(path, as_version=4)
        client = NotebookClient(book, timeout=300, kernel_name="python3",
                                resources={"metadata": {"path": str(path.parent)}})
        client.execute()
        nbformat.validate(book)
        nbformat.write(book, path)
        print(f"Đã chạy và lưu {path.name}", flush=True)


if __name__ == "__main__":
    main()
