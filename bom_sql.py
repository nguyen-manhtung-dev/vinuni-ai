import sqlite3
import pandas as pd

bom = pd.read_csv("bom_sach.csv")
ket_noi = sqlite3.connect("bom.db")
bom.to_sql("bom", ket_noi, if_exists="replace", index=False)

print("Đã ghi", len(bom), "dòng vào bảng bom trong file bom.db")

def hoi(tieu_de, cau_lenh):
    print("\n" + tieu_de)
    print(pd.read_sql(cau_lenh, ket_noi))

hoi("Toàn bộ bảng BOM:", "SELECT * FROM bom")
hoi("Dây màu đỏ:", "SELECT ma_linh_kien, chieu_dai_mm FROM bom WHERE mau_day = 'do'")

hoi("Dây dài trên 500mm, dài nhất trước:",
    "SELECT ma_linh_kien, mau_day, chieu_dai_mm FROM bom WHERE chieu_dai_mm > 500 ORDER BY chieu_dai_mm DESC")
hoi("Đếm và trung bình theo màu:",
    "SELECT mau_day, COUNT(*) AS so_day, AVG(chieu_dai_mm) AS dai_trung_binh FROM bom GROUP BY mau_day ORDER BY so_day DESC")
hoi("Dây có tiết diện từ 0.75 trở lên, tiết diện lớn nhất trước:",
    "SELECT ma_linh_kien, tiet_dien FROM bom WHERE tiet_dien >= 0.75 ORDER BY tiet_dien DESC")
hoi("Tổng chiều dài cả 6 dây:",
    "SELECT SUM(chieu_dai_mm) AS tong_chieu_dai_mm FROM bom")
ket_noi.close()
