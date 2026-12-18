"""Biên dịch cả hai PDF mà không ghi các tệp trung gian vào thư mục bài tập."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
OUTPUTS = {
    "translation": "MAT3565_De_bai_Tieng_Viet.pdf",
    "solutions": "MAT3565_Loi_giai_chi_tiet.pdf",
}


def main():
    with TemporaryDirectory(prefix="mat3565-") as folder:
        for name, filename in OUTPUTS.items():
            cmd = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode",
                   "-halt-on-error", f"-output-directory={folder}",
                   f"-jobname={name}", f"source/{name}/main.tex"]
            for _ in range(2):
                result = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE,
                                        stderr=subprocess.STDOUT, text=True)
                if result.returncode:
                    raise RuntimeError(result.stdout[-2500:])
            for line in result.stdout.splitlines():
                if "Overfull" in line or "Missing character:" in line:
                    print(line)
            shutil.copyfile(Path(folder) / (name + ".pdf"), ROOT / filename)
            print(filename)


if __name__ == "__main__":
    main()
