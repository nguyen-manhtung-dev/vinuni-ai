# vinuni-ai — Hành trình chuyển hướng sang lập trình AI

Repo này ghi lại quá trình tự học của tôi từ tháng 12/2026, hướng tới
chương trình AI Thực chiến của VinUni (mốc tháng 5/2027) và công việc
lập trình AI trong ngành ô tô.

Tôi có nền tảng cao đẳng CNTT và hơn 10 năm thiết kế dây điện ô tô
(wiring harness). Các bài tập ở đây dùng kinh nghiệm đó: kiểm tra và
làm sạch dữ liệu BOM giả lập bằng Python, pandas và SQL — toàn bộ dữ
liệu đều tự tạo, không dùng tài liệu nội bộ của công ty.

## Kết quả nổi bật

- Kiểm tra BOM tự động: phát hiện mã trùng, thiếu màu/tiết diện,
  chiều dài bất thường, xuất báo cáo lỗi `bao_cao_loi.csv`
- Làm sạch dữ liệu: chuẩn hoá màu dây, bỏ dòng trùng, tách dòng thiếu
  ra chờ người kiểm tra thay vì tự điền số
- Truy vấn SQL (SQLite): thống kê chiều dài dây theo nhà cung cấp,
  tìm linh kiện chưa có nhà cung cấp bằng LEFT JOIN
- Biểu đồ matplotlib gắn ngay trong README này

![Tong chieu dai day theo nha cung cap](bieu_do_nha_cung_cap.png)

![Chieu dai tung day](bieu_do_chieu_dai.png)

## Nội dung đã học

- `main.py` — đọc/ghi file JSON, tính điểm trung bình nhiều môn học
- `api_demo.py` — gọi API bằng thư viện requests, xử lý lỗi 404
- `api_nhieu_nguoi.py` — vòng lặp gọi API lấy danh sách người dùng
- `du_lieu.py` — NumPy và pandas: mảng số, bảng dữ liệu, lọc và lưu CSV
- `bom_kiem_tra.py` — đọc BOM giả lập từ CSV, kiểm tra mã trùng/thiếu dữ liệu/chiều dài bất thường, xuất `bao_cao_loi.csv`
- `bom_lam_sach.py` — chuẩn hoá màu dây, bỏ dòng trùng, tách dòng thiếu dữ liệu, xuất `bom_sach.csv` và `bom_can_kiem_tra.csv`
- `bom_sql.py` — SQL cơ bản với SQLite: SELECT, WHERE, ORDER BY, GROUP BY trên bảng BOM sạch
- `bom_join.py` — SQL JOIN: nối bảng BOM với bảng nhà cung cấp, LEFT JOIN tìm linh kiện chưa có nhà cung cấp, thống kê theo nhà cung cấp
- `bom_bieu_do.py` — biểu đồ matplotlib: tổng chiều dài dây theo nhà cung cấp, số dây theo màu
![Tong chieu dai day theo nha cung cap](bieu_do_nha_cung_cap.png)
![Chieu dai tung day](bieu_do_chieu_dai.png)
- `bayes_kiem_tra.py` — định lý Bayes qua bài toán kiểm tra chất lượng: máy báo lỗi thì khả năng lỗi thật chỉ 27,9% khi tỷ lệ lỗi nền là 2%
- `phuong_sai_day.py` — kỳ vọng và phương sai qua số đo chiều dài dây giả lập: hai máy cùng trung bình 500 mm nhưng độ lệch chuẩn 1,67 mm và 7,97 mm
## Công cụ

Python, pip, môi trường ảo .venv, Git và GitHub.