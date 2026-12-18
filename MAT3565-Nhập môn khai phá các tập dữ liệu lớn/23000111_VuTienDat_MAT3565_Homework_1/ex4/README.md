# Search vectors with random hyperplanes

Chạy trong thư mục bài với Python 3.14.4 và NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python solution.py
```

Dữ liệu nhỏ gồm hw04_vectors.csv và hw04_hyperplanes.csv. Dòng đầu của bảng vector là q.

Chạy python3 generate_scale_data.py để tạo lại scale_vectors.npz. 

Dùng seed 42 cho 64 pháp tuyến Gaussian. Chương trình ghi lại experiment.csv. Thời gian tính bằng ms, lấy trung vị năm lượt sau một lượt làm nóng. Mỗi lần chạy có thể khác. Các số đo trong PDF là của lần chạy khi lập báo cáo. Hai cột dung lượng là ước tính lý tưởng, tính bằng byte.

Máy kiểm tra dùng Ubuntu 26.04, Intel Core i7-1165G7 và 18.7 GiB RAM.
