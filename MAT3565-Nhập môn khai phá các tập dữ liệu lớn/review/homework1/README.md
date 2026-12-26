# MAT3565 · Bộ bài tập Mining Massive Datasets

- [Đề gốc tiếng Anh](Mining_Massive_Datasets_Homework_Set.pdf)
- [Đề tiếng Việt, 11 trang](MAT3565_De_bai_Tieng_Viet.pdf)
- [Lời giải chi tiết, 62 trang](MAT3565_Loi_giai_chi_tiet.pdf)

Bản dịch giữ cách đánh số trang của đề gốc. Mở trang 2 của bản lời giải và chọn tên bài hoặc số câu. Hai trang cuối tổng hợp công thức. Các trang đề trong bản lời giải dùng chung nguồn với bản dịch.

| Bài | Trang đề trong bản lời giải | Notebook |
| --- | ---: | --- |
| 1 · Apriori | 4 | [HW01](notebooks/HW01_Apriori.ipynb) |
| 2 · Bán lẻ | 10 | Thiết kế và tính tay |
| 3 · MinHash | 14 | [HW03](notebooks/HW03_MinHash_LSH.ipynb) |
| 4 · Siêu phẳng ngẫu nhiên | 21 | [HW04](notebooks/HW04_Random_Hyperplanes.ipynb) |
| 5 · Gộp tin | 27 | Thiết kế và tính xác suất |
| 6 · Lọc cộng tác | 31 | [HW06](notebooks/HW06_Collaborative_Filtering.ipynb) |
| 7 · Gợi ý khóa học | 37 | Thiết kế và ví dụ |
| 8 · PageRank | 41 | [HW08](notebooks/HW08_PageRank.ipynb) |
| 9 · Hội tụ | 47 | Chứng minh |
| 10 · Dịch vụ bài báo | 53 | Báo cáo trang 54–58, phụ lục trang 59–60 |

## Chạy lại bằng Python 3.12

Từ thư mục `review`, dùng môi trường độc lập trên Linux hoặc macOS.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run_notebooks.py
```

Có thể dùng uv nếu máy đã cài công cụ này.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python run_notebooks.py
```

Mỗi notebook chạy trong một kernel mới, có kiểm tra bằng assert. Lệnh ghi lại đầu ra notebook và biểu đồ trong `source/figures`. Có thể mở từng tệp trong Jupyter hoặc VS Code và chạy lần lượt từ ô đầu. Chọn kernel của môi trường vừa cài. Không cần tải dữ liệu từ mạng.

## Nguồn dữ liệu và giới hạn

Các tệp CSV nhỏ trong `data` được dựng lại từ các bảng của đề. Danh sách mục dùng dấu |, ô rating thiếu để trống. Bảng nút có cả F dù không có cạnh nào chứa F.

**Không có ZIP hoặc bộ sinh dữ liệu gốc trong thư mục nhận được.** [Mã sinh thay thế](data/generate_scale_data.py) được viết riêng cho hai thí nghiệm. Kết quả đo không đại diện cho bộ sinh gốc.

- HW01 dùng seed 3565 cho các lượt rút và 3566 cho bộ sản phẩm đồng xuất hiện. Thời gian khai phá và đỉnh cấp phát Python được đo ở hai lượt khác nhau. Bộ nhớ đo bằng tracemalloc loại trừ dữ liệu đã sinh.
- HW03 dùng hoán vị ngẫu nhiên với các seed 0–4, cùng tiền tố giữa các độ dài.
- HW04 dùng seed 3565 để sinh vector và 42 cho các pháp tuyến. Đo trung vị năm lượt sau một lượt làm nóng. Thời gian truy vấn ghi trong bảng là tổng cho 40 truy vấn.
- HW06 và HW08 không dùng ngẫu nhiên. Ví dụ HW10 dùng dữ liệu minh họa được mô tả trong phụ lục.

Các notebook nhập trực tiếp hàm sinh. Nếu cần xuất riêng hai CSV giỏ lớn và tệp NPZ vector, chạy `.venv/bin/python data/generate_scale_data.py`. Kết quả lưu ngay trong `data`.

PDF ghi lại lần đo ban đầu. Thời gian, bộ nhớ và thứ tự in các tập hợp có thể thay đổi qua từng lượt chạy. Nếu cập nhật báo cáo cho lần đo mới, thay số liệu thời gian và bộ nhớ trong `source/solutions/01.tex`, `source/solutions/04.tex` cùng thông tin máy trong `source/solutions/main.tex` trước khi biên dịch.

## Biên dịch PDF

Cần XeLaTeX với các gói trong `source/style.tex` (gồm fontspec, amsmath, TikZ, hyperref, enumitem, needspace, booktabs và fancyhdr) cùng phông Noto Serif, Noto Sans và Noto Sans Mono. Đã có sẵn biểu đồ nên có thể biên dịch mà không chạy lại thí nghiệm.

Trong VS Code với LaTeX Workshop, mở một trong hai tệp sau rồi nhấn **Ctrl+Alt+B**.

- [Lời giải chi tiết](source/solutions/main.tex) tạo `source/solutions/build/main.pdf`.
- [Đề tiếng Việt](source/translation/main.tex) tạo `source/translation/build/main.pdf`.

Nếu cần chọn trình biên dịch thủ công, mở **LaTeX Workshop: Build with recipe** và chọn `latexmk (xelatex)`. Gói `fontspec` không chạy với pdfLaTeX. Tệp `source/style.tex` chứa định dạng dùng chung. Khi mở tệp này, LaTeX Workshop mặc định biên dịch bản lời giải.

Để cập nhật cả hai PDF có tên bắt đầu bằng `MAT3565_`, chạy lệnh sau từ thư mục `review`.

```sh
python3 build_pdfs.py
```

Chương trình biên dịch hai lượt cho mỗi tài liệu để cập nhật liên kết và số trang. Đề tiếng Anh được giữ nguyên.
