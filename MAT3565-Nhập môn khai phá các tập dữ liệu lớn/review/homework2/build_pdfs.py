"""Biên dịch toàn bộ PDF của Homework 2 (XeLaTeX cho source/ và pdfLaTeX cho ex1..ex6) và đóng gói file zip."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parent

UNIFIED_OUTPUTS = {
    "translation": "MAT3565_De_bai_Tieng_Viet.pdf",
    "solutions": "MAT3565_Loi_giai_chi_tiet.pdf",
}

EXERCISES = [
    ("ex1", "Principle_of_node_embedding.pdf"),
    ("ex2", "Principle_of_a_graph_neural_network.pdf"),
    ("ex3", "Sampling_a_regional_clickstream.pdf"),
    ("ex4", "Bloom_filtering_for_event_ingestion.pdf"),
    ("ex5", "Estimating_distinct_elements_in_a_stream.pdf"),
    ("ex6", "Submodular_optimization_for_campaign_selection.pdf"),
]

ZIP_NAME = "23000111_VuTienDat_MAT3565_Homework_2.zip"
ZIP_TOP = "23000111_VuTienDat_MAT3565_Homework_2"


def check_warnings(label: str, stdout: str) -> None:
    issues = [
        line
        for line in stdout.splitlines()
        if "Overfull" in line or "Missing character:" in line or "LaTeX Warning: Reference" in line
    ]
    if issues:
        print(f"  [WARN] {label}:")
        for line in issues:
            print(f"    {line}")


def build_unified() -> None:
    with TemporaryDirectory(prefix="mat3565-hw2-") as folder:
        for name, filename in UNIFIED_OUTPUTS.items():
            tex_path = ROOT / "source" / name / "main.tex"
            if not tex_path.exists():
                print(f"[SKIP] {filename} (chưa có {tex_path.relative_to(ROOT)})")
                continue
            cmd = [
                "xelatex",
                "-no-shell-escape",
                "-interaction=nonstopmode",
                "-halt-on-error",
                f"-output-directory={folder}",
                f"-jobname={name}",
                f"source/{name}/main.tex",
            ]
            last_out = ""
            for _ in range(2):
                result = subprocess.run(
                    cmd,
                    cwd=ROOT,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                last_out = result.stdout
                if result.returncode:
                    raise RuntimeError(f"XeLaTeX lỗi ở {name}:\n{result.stdout[-2500:]}")
            check_warnings(filename, last_out)
            shutil.copyfile(Path(folder) / f"{name}.pdf", ROOT / filename)
            print(f"[OK] {filename}")


def build_exercises() -> None:
    for ex_dir, pdf_name in EXERCISES:
        latex_dir = ROOT / ex_dir / "latex"
        report_tex = latex_dir / "report.tex"
        if not report_tex.exists():
            print(f"[SKIP] {ex_dir}/{pdf_name} (chưa có report.tex)")
            continue
        with TemporaryDirectory(prefix=f"mat3565-{ex_dir}-") as folder:
            cmd = [
                "pdflatex",
                "-no-shell-escape",
                "-interaction=nonstopmode",
                "-halt-on-error",
                f"-output-directory={folder}",
                "report.tex",
            ]
            last_out = ""
            for _ in range(2):
                result = subprocess.run(
                    cmd,
                    cwd=latex_dir,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                last_out = result.stdout
                if result.returncode:
                    raise RuntimeError(f"pdfLaTeX lỗi ở {ex_dir}:\n{result.stdout[-2500:]}")
            check_warnings(f"{ex_dir}/{pdf_name}", last_out)
            shutil.copyfile(Path(folder) / "report.pdf", ROOT / ex_dir / pdf_name)
            print(f"[OK] {ex_dir}/{pdf_name}")


def build_zip() -> None:
    missing = [ex for ex, pdf in EXERCISES if not (ROOT / ex / pdf).exists()]
    if missing:
        print(f"[SKIP] {ZIP_NAME} (thiếu PDF cho {missing})")
        return
    zip_path = ROOT / ZIP_NAME
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for ex_dir, pdf_name in EXERCISES:
            files = [
                ROOT / ex_dir / pdf_name,
                ROOT / ex_dir / "latex" / "report.tex",
                ROOT / ex_dir / "latex" / "theme.tex",
                ROOT / ex_dir / "latex" / "logo_hus.png",
            ]
            for f in files:
                arcname = f"{ZIP_TOP}/{f.relative_to(ROOT).as_posix()}"
                zf.write(f, arcname)
    print(f"[OK] {ZIP_NAME}")


def main() -> None:
    build_unified()
    build_exercises()
    build_zip()


if __name__ == "__main__":
    main()
