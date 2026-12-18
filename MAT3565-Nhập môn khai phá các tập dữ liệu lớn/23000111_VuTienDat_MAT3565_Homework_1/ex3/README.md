# Find similar sets with MinHash

Chạy trong thư mục bài với Python 3.14.4 và NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python solution.py
```

Hai tệp `hw03_sets.csv` và `hw03_permutations.csv` chứa sáu tập và sáu thứ tự trong đề. Mỗi phần tử cách nhau bằng dấu |.

Chạy chương trình để in kết quả năm câu và tạo lại `mae.csv`. Mỗi độ dài 24, 96, 384 dùng seed 0–4. Với cùng seed, các độ dài dùng chung đoạn đầu của dãy hoán vị. Biểu đồ PGFPlots đọc trực tiếp bảng MAE này.

Máy kiểm tra dùng Ubuntu 26.04, Intel Core i7-1165G7 và 18.7 GiB RAM.

## Biên dịch PDF

Chạy các lệnh sau từ thư mục bài. Cần TeX Live với pdfLaTeX, tiếng Việt T5, TikZ và latexmk.

```sh
latexmk -cd -pdf -outdir=build latex/report.tex
cp latex/build/report.pdf Find_similar_sets_with_MinHash.pdf
```
