# Predict ratings with collaborative filtering

Chạy trong thư mục bài với Python 3.14.4 và NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python solution.py
```

hw06_ratings.csv lưu các rating, ô trống nghĩa là chưa quan sát. hw06_holdout.csv xác định bốn ô cần che đồng thời. Chương trình in kết quả gốc và kết quả sau khi huấn luyện lại, có kiểm tra trường hợp không có hàng xóm. Tất cả phép tính đều xác định, không dùng seed.

Máy kiểm tra dùng Ubuntu 26.04, Intel Core i7-1165G7 và 18.7 GiB RAM.

## Biên dịch PDF

Chạy các lệnh sau từ thư mục bài. Cần TeX Live với pdfLaTeX, tiếng Việt T5, TikZ và latexmk.

```sh
latexmk -cd -pdf -outdir=build latex/report.tex
cp latex/build/report.pdf Predict_ratings_with_collaborative_filtering.pdf
```
