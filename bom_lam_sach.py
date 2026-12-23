import pandas as pd

bom = pd.read_csv("bom_ban.csv")

print("Số dòng ban đầu:", len(bom))
print("\nMàu dây trước khi chuẩn hoá:")
print(bom["mau_day"].unique())

bom["mau_day"] = bom["mau_day"].str.strip().str.lower()

print("\nMàu dây sau khi chuẩn hoá:")
print(bom["mau_day"].unique())
sach = bom.drop_duplicates()
print("\nSau khi bỏ dòng trùng còn:", len(sach), "dòng")

thieu = sach[sach[["mau_day", "tiet_dien"]].isna().any(axis=1)]
print("\nDòng thiếu màu hoặc tiết diện (cần người kiểm tra):")
print(thieu)

sach = sach.dropna(subset=["mau_day", "tiet_dien"]).copy()
print("\nBảng sạch cuối cùng:", len(sach), "dòng")
print(sach)
sach.to_csv("bom_sach.csv", index=False, encoding="utf-8-sig")
thieu.to_csv("bom_can_kiem_tra.csv", index=False, encoding="utf-8-sig")
print("\nĐã xuất bom_sach.csv và bom_can_kiem_tra.csv")

print("\nThống kê theo màu dây (bảng sạch):")
print(sach.groupby("mau_day")["chieu_dai_mm"].agg(["count", "mean"]))

sach["canh_bao"] = ""
sach.loc[sach["chieu_dai_mm"] > 1000, "canh_bao"] = "qua_dai"
sach.loc[sach["chieu_dai_mm"] < 100, "canh_bao"] = "qua_ngan"
print("\nBảng sạch kèm cột cảnh báo:")
print(sach)

sach.to_csv("bom_sach.csv", index=False, encoding="utf-8-sig")
print("\nĐã cập nhật bom_sach.csv với cột canh_bao")