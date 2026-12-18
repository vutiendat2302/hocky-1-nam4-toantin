# Cấu trúc báo cáo khóa luận tốt nghiệp

Tài liệu chính: `report/main.tex` (biên dịch ra `report/main.pdf`).

| STT | Nội dung | Tệp nguồn / Lệnh LaTeX | Trạng thái |
| :---: | :--- | :--- | :--- |
| 1 | Trang bìa | `frontmatter/01_cover.tex` | Đã có |
| 2 | Trang phụ bìa | `frontmatter/02_subcover.tex` | Đã có |
| 3 | Lời cảm ơn | `frontmatter/03_acknowledgments.tex` | Đã có |
| 4 | Tóm tắt | `frontmatter/04_abstract.tex` | Đã có |
| 5 | Mục lục | `\tableofcontents` (trong `main.tex`) | Tự động |
| 6 | Danh mục hình vẽ | `\listoffigures` (trong `main.tex`) | Tự động |
| 7 | Danh mục bảng biểu | `\listoftables` (trong `main.tex`) | Tự động |
| 8 | Danh mục ký hiệu và chữ viết tắt | `frontmatter/05_symbols.tex` | Đã có |
| 9 | Mở đầu | `chapters/00_introduction.tex` | Đã có |
| 10 | Chương 1. Tổng quan nghiên cứu | `chapters/01_literature_review.tex` | Đã có |
| 11 | Chương 2. Mô hình toán học và phương pháp giải | `chapters/02_methodology.tex` *(khung sẵn)* | Chưa kích hoạt |
| 12 | Chương 3. Thực nghiệm và đánh giá kết quả | `chapters/03_experiments.tex` *(khung sẵn)* | Chưa kích hoạt |
| 13 | Kết luận và hướng phát triển | `chapters/04_conclusion.tex` *(khung sẵn)* | Chưa kích hoạt |
| 14 | Tài liệu tham khảo | `backmatter/01_references.tex` + `reference.bib` | Đã có |
| 15 | Phụ lục | `backmatter/02_appendix.tex` *(khung sẵn)* | Chưa kích hoạt |

## Thư mục hỗ trợ

- `report/preamble.tex`: Khai báo gói, phông chữ, căn lề, bảng màu và khung bìa.
- `report/figures/`: Các hình vẽ TikZ (`fig_1_1_transport_modes.tex`, `fig_1_2_planning_timeline.tex`, ...).
- `report/assets/`: Hình ảnh dùng chung (`logo_hus.png`) và thư mục `private/` (bị loại trừ qua `.gitignore`, lưu tài nguyên riêng tư cục bộ).
- `report/Makefile` & `report/.latexmkrc`: Cấu hình biên dịch PDF vào `report/build/` và xuất ra `report/main.pdf`.
