# Báo cáo Khóa luận tốt nghiệp (LaTeX)

Thư mục `report/` chứa **mã nguồn LaTeX** của Khóa luận tốt nghiệp ngành **Toán Tin** (Khoa Toán - Cơ - Tin học, Trường Đại học Khoa học Tự nhiên — ĐHQGHN). Trên Git chỉ theo dõi mã nguồn `.tex`, `.bib`, tệp cấu hình biên dịch và tài nguyên ảnh công khai; thư mục `build/` và tệp `main.pdf` sinh ra được loại trừ qua `.gitignore`.

- **Tên đề tài (Tiếng Việt):** *Tối ưu hóa ghép cặp lệnh trả–đóng và điều phối vận tải container theo thời gian thực tại VSICO*
- **Tên đề tài (Tiếng Anh):** *Real-Time Optimization of Import–Export Order Matching and Container Drayage Dispatch at VSICO*
- **Sinh viên thực hiện:** Vũ Tiến Đạt (MSV: `23000111`)
- **Giảng viên hướng dẫn:** ThS. Trần Bùi Quang Long — Công ty VSICO

---

## Cấu trúc tệp và ánh xạ 15 mục khóa luận

```text
report/
├── main.tex                              # File gốc điều phối biên dịch (theo thứ tự 15 mục)
├── preamble.tex                          # Cấu hình gói lệnh, lề A4, font Times T5, header/footer, biblatex, TikZ
├── reference.bib                         # Cơ sở dữ liệu tài liệu tham khảo (BibLaTeX / Biber)
├── .latexmkrc                            # Cấu hình latexmk (pdfLaTeX + Biber, output trung gian vào build/)
├── Makefile                              # Lệnh build/clean nhanh
├── assets/
│   ├── logo_hus.png                      # Logo Trường ĐHKHTN (công khai)
│   └── private/                          # [IGNORED] Tài nguyên riêng tư (ví dụ ảnh chữ ký cá nhân)
├── frontmatter/
│   ├── 01_cover.tex                      # [01] Trang bìa chính
│   ├── 02_subcover.tex                   # [02] Trang phụ bìa (MSV, ngành Toán Tin, GVHD)
│   ├── 03_acknowledgments.tex            # [03] Lời cảm ơn
│   ├── 04_abstract.tex                   # [04] Tóm tắt (Tiếng Việt & Abstract Tiếng Anh)
│   └── 05_symbols.tex                    # [08] Danh mục ký hiệu và chữ viết tắt
├── chapters/
│   ├── 00_introduction.tex               # [09] Mở đầu
│   ├── 01_literature_review.tex          # [10] Chương 1. Tổng quan nghiên cứu
│   ├── 02_methodology.tex                # [11] Chương 2. Mô hình toán học và phương pháp giải
│   ├── 03_experiments.tex                # [12] Chương 3. Thực nghiệm và đánh giá kết quả
│   └── 04_conclusion.tex                 # [13] Kết luận và hướng phát triển
├── backmatter/
│   ├── 01_references.tex                 # [14] Tài liệu tham khảo
│   └── 02_appendix.tex                   # [15] Phụ lục
└── figures/
    ├── fig_1_1_transport_modes.tex       # Hình 1.1 (TikZ): Vận chuyển độc lập vs Ghép cặp lệnh trả–đóng
    └── fig_1_2_planning_timeline.tex     # Hình 1.2 (TikZ): Các mốc tiếp nhận và cập nhật kế hoạch tại VSICO
```

*(Các mục `[05] Mục lục`, `[06] Danh mục hình vẽ`, `[07] Danh mục bảng biểu` được sinh tự động trong `main.tex`).*

---

## Hướng dẫn biên dịch

### 1. Biên dịch cục bộ (khuyên dùng)
Từ thư mục `report/`:

```bash
make
```

Các lệnh hỗ trợ khác:
- `make clean`: xóa thư mục tệp trung gian `build/`.
- `make distclean`: xóa cả `build/` và `main.pdf`.

Hoặc chạy chuỗi lệnh thủ công `pdflatex + biber`:
```bash
pdflatex main.tex
biber main
pdflatex main.tex
pdflatex main.tex
```

### 2. Biên dịch trên Overleaf
- Tải nội dung thư mục `report/` (trừ `build/` và `assets/private/` nếu không cần) lên Overleaf.
- Trong **Menu → Compiler**, chọn **`pdfLaTeX`** và **Main document** là `main.tex`.

---

## Quy ước khi viết tiếp các chương

1. **Tuân thủ chuẩn đặt tên** trong [`../NAMING_CONVENTIONS.md`](../NAMING_CONVENTIONS.md): tệp có thứ tự dùng `NN_english_snake_case.tex`, hình TikZ dùng `fig_<chương>_<stt>_<mô_tả>.tex`.
2. **Kích hoạt các chương mới:** Bỏ dấu `%` trước dòng `\input{chapters/02_methodology}`, `\input{chapters/03_experiments}`, `\input{chapters/04_conclusion}` hoặc `\input{backmatter/02_appendix}` trong `main.tex` khi hoàn thiện nội dung.
3. **Ký hiệu & trích dẫn:** Bổ sung ký hiệu mới vào `frontmatter/05_symbols.tex`; thêm tài liệu tham khảo đã xác minh metadata vào `reference.bib` và trích dẫn bằng `\cite{key}` (không chèn chuỗi `DOI` thô trong đoạn văn).
4. **Dấu câu tiếng Việt trong `pdfLaTeX`:** Dùng `--` cho gạch ngang ngắn (`trả--đóng`), `---` cho gạch ngang dài và `` ``...'' `` cho dấu ngoặc kép.
