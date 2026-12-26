"""Biên dịch bộ tài liệu tổng hợp MAT3565 tại final/full/ (pdfLaTeX + Biber)."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
OUTPUT_PDF = ROOT / "MAT3565_Full_Notes.pdf"


def run_step(cmd: list[str], cwd: Path, label: str) -> str:
    res = subprocess.run(
        cmd,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if res.returncode != 0:
        raise RuntimeError(f"Lỗi ở bước {label}:\n{res.stdout[-3000:]}")
    return res.stdout


def main() -> None:
    with TemporaryDirectory(prefix="mat3565-full-") as tmp:
        tmp_path = Path(tmp)
        pdflatex_cmd = [
            "pdflatex",
            "-no-shell-escape",
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-output-directory={tmp_path}",
            "main.tex",
        ]
        # Lượt 1: sinh .bcf cho biber
        run_step(pdflatex_cmd, ROOT, "pdflatex (pass 1)")
        # Lượt 2: biber xử lý BibLaTeX (chỉ rõ đường dẫn main.bcf trong tmp_path)
        biber_out = run_step(
            [
                "biber",
                "--input-directory",
                str(ROOT),
                "--output-directory",
                str(tmp_path),
                str(tmp_path / "main.bcf"),
            ],
            ROOT,
            "biber",
        )
        for line in biber_out.splitlines():
            if "WARN" in line or "ERROR" in line:
                print(f"  [BIBER] {line}")
        # Lượt 3 & 4: hoàn thiện mục lục, số trang và trích dẫn
        run_step(pdflatex_cmd, ROOT, "pdflatex (pass 2)")
        last_out = run_step(pdflatex_cmd, ROOT, "pdflatex (pass 3)")

        warnings = [
            line
            for line in last_out.splitlines()
            if "Overfull" in line
            or "Missing character:" in line
            or "Undefined" in line
            or "LaTeX Warning: Reference" in line
            or "Citation" in line
        ]
        if warnings:
            print("[WARN] Phát hiện cảnh báo LaTeX:")
            for w in warnings:
                print(f"  {w}")
        shutil.copyfile(tmp_path / "main.pdf", OUTPUT_PDF)
        print(f"[OK] Đã xuất {OUTPUT_PDF.name}")


if __name__ == "__main__":
    main()
