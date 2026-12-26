# MAT3565 · Homework 2 — Mining Massive Datasets

Thư mục này chứa trọn bộ bản dịch đề, lời giải chi tiết, 6 báo cáo nộp bài bìa HUS, tệp nén nộp bài và chương trình Python kiểm chứng độc lập cho **Homework 2** (6 bài, tổng 100 điểm).

## Các tệp chính

- [Đề gốc tiếng Anh](Mining_Massive_Datasets_Homework_2.pdf)
- [Đề bài tiếng Việt](MAT3565_De_bai_Tieng_Viet.pdf)
- [Lời giải chi tiết (kèm bảng công thức & đối chiếu slide)](MAT3565_Loi_giai_chi_tiet.pdf)
- [Gói nộp bài bìa HUS (`ex1`–`ex6`)](23000111_VuTienDat_MAT3565_Homework_2.zip)
- [Script kiểm chứng số liệu & mô phỏng](verify_hw2.py)

## Danh mục 6 bài và tài liệu đối chiếu

| Bài | Chủ đề | Điểm | Báo cáo nộp bìa HUS | Tài liệu đối chiếu (`theory/` & `pratice/`) |
| :---: | :--- | ---: | :--- | :--- |
| 1 | Principle of node embedding | 20 | [PDF](ex1/Principle_of_node_embedding.pdf) | `12-graphemb.pdf` (5–11, 26–52, 66), `13-GNNs.pdf` (5–6) |
| 2 | Principle of a graph neural network | 15 | [PDF](ex2/Principle_of_a_graph_neural_network.pdf) | `13-GNNs.pdf` (5–6, 16–25, 39–46, 69) |
| 3 | Sampling a regional clickstream | 20 | [PDF](ex3/Sampling_a_regional_clickstream.pdf) | `16-streams.pdf` (11–21), `lab08/reservoir_sampling.ipynb` |
| 4 | Bloom filtering for event ingestion | 15 | [PDF](ex4/Bloom_filtering_for_event_ingestion.pdf) | `16-streams.pdf` (23–33), `lab07/Bloom_filtering.ipynb` |
| 5 | Estimating distinct elements in a stream | 15 | [PDF](ex5/Estimating_distinct_elements_in_a_stream.pdf) | `16-streams.pdf` (35–44), `lab09/estimate_number_elements.ipynb` |
| 6 | Submodular optimization for campaign selection | 15 | [PDF](ex6/Submodular_optimization_for_campaign_selection.pdf) | `18-submodular.pdf` (9–23, 35–39), `lab10/max_cover_exercise.ipynb` |

## Chạy kiểm chứng Python và biên dịch lại PDF

Từ thư mục `review/homework2`:

```sh
python3 verify_hw2.py
python3 build_pdfs.py
```

- `verify_hw2.py` chỉ sử dụng thư viện chuẩn của Python 3, kiểm chứng bằng `assert` toàn bộ phân số chính xác, số làm tròn 4 chữ số thập phân, vết tay và mô phỏng Monte Carlo cho cả 6 bài.
- `build_pdfs.py` tự động biên dịch:
  - 2 tệp tổng hợp (`MAT3565_De_bai_Tieng_Viet.pdf`, `MAT3565_Loi_giai_chi_tiet.pdf`) bằng **XeLaTeX** (2 lượt, dùng `source/style.tex` và phông Noto Serif / Noto Sans / Noto Sans Mono).
  - 6 tệp nộp bài bìa HUS trong `ex1/`–`ex6/` bằng **pdfLaTeX** (2 lượt, dùng `latex/theme.tex` và `latex/logo_hus.png`).
  - Đóng gói sạch tệp `23000111_VuTienDat_MAT3565_Homework_2.zip` (không kèm tệp trung gian).
