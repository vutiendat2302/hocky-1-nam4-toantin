# Compute PageRank on a directed graph

Chạy trong thư mục bài với Python 3.14.4 và NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python solution.py
```

hw08_nodes.csv chứa cả đỉnh treo F. Mỗi dòng của hw08_edges.csv là một cạnh từ src đến dst. Chương trình cập nhật theo danh sách cạnh, in ba vòng đầu, kết quả cho ba hệ số suy giảm và trường hợp cá nhân hóa. Không dùng số ngẫu nhiên.

Máy kiểm tra dùng Ubuntu 26.04, Intel Core i7-1165G7 và 18.7 GiB RAM.

## Biên dịch PDF

Chạy các lệnh sau từ thư mục bài. Cần TeX Live với pdfLaTeX, tiếng Việt T5, TikZ và latexmk.

```sh
latexmk -cd -pdf -outdir=build latex/report.tex
cp latex/build/report.pdf Compute_PageRank_on_a_directed_graph.pdf
```
