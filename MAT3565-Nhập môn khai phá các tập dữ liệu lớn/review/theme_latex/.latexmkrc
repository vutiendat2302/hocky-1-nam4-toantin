# Cấu hình latexmk biên dịch báo cáo bằng pdfLaTeX + Biber
$pdf_mode = 1;
$bibtex_use = 2;
$out_dir = 'build';
$pdflatex = 'pdflatex -interaction=nonstopmode -halt-on-error -synctex=1 %O %S';
