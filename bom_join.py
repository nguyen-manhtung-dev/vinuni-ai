import sqlite3
import pandas as pd

ket_noi = sqlite3.connect("bom.db")

def hoi(tieu_de, cau_lenh):
    print("\n" + tieu_de)
    print(pd.read_sql(cau_lenh, ket_noi))

hoi("Bảng BOM đọc từ bom.db:", "SELECT * FROM bom")

nha_cung_cap = pd.DataFrame({
    "ma_linh_kien": ["W001", "W002", "W005", "W006", "W007", "W099"],
    "nha_cung_cap": ["An Phat", "An Phat", "Minh Khai", "Song Hong", "Minh Khai", "An Phat"],
    "thoi_gian_giao_ngay": [7, 7, 14, 5, 14, 7],
})
nha_cung_cap.to_sql("nha_cung_cap", ket_noi, if_exists="replace", index=False)
print("\nĐã ghi", len(nha_cung_cap), "dòng vào bảng nha_cung_cap")

hoi("Bảng nhà cung cấp:", "SELECT * FROM nha_cung_cap")

hoi("BOM nối nhà cung cấp (JOIN thường):",
    "SELECT bom.ma_linh_kien, bom.mau_day, nha_cung_cap.nha_cung_cap "
    "FROM bom JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien")

hoi("BOM nối nhà cung cấp (LEFT JOIN):",
    "SELECT bom.ma_linh_kien, bom.mau_day, nha_cung_cap.nha_cung_cap "
    "FROM bom LEFT JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien")

hoi("Tổng chiều dài dây theo nhà cung cấp:",
    "SELECT nha_cung_cap.nha_cung_cap, COUNT(*) AS so_day, "
    "SUM(bom.chieu_dai_mm) AS tong_chieu_dai_mm "
    "FROM bom JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien "
    "GROUP BY nha_cung_cap.nha_cung_cap "
    "ORDER BY tong_chieu_dai_mm DESC")
hoi("Dây giao từ 14 ngày trở lên:",
    "SELECT bom.ma_linh_kien, nha_cung_cap.nha_cung_cap, nha_cung_cap.thoi_gian_giao_ngay "
    "FROM bom JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien "
    "WHERE nha_cung_cap.thoi_gian_giao_ngay >= 14")
hoi("Linh kiện chưa có nhà cung cấp:",
    "SELECT bom.ma_linh_kien, bom.mau_day "
    "FROM bom LEFT JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien "
    "WHERE nha_cung_cap.nha_cung_cap IS NULL")

ket_noi.close()