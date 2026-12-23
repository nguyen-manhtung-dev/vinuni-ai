import pandas as pd

bom = pd.read_csv("bom_du_lieu.csv")

print("Bảng BOM đọc từ file CSV:")
print(bom)
print("\nSố dòng:", len(bom))
print("\nKiểu dữ liệu từng cột:")
print(bom.dtypes)
trung = bom[bom.duplicated("ma_linh_kien", keep=False)]
print("\nMã linh kiện bị trùng:")
print(trung)

thieu = bom[bom[["mau_day", "tiet_dien"]].isna().any(axis=1)]
print("\nDòng thiếu màu dây hoặc tiết diện:")
print(thieu)

bat_thuong = bom[(bom["chieu_dai_mm"] > 1000) | (bom["chieu_dai_mm"] < 100)]
print("\nChiều dài bất thường (trên 1000mm hoặc dưới 100mm):")
print(bat_thuong)
def gan_loi(bang, loai):
    ket_qua = bang.copy()
    ket_qua["loai_loi"] = loai
    return ket_qua

bao_cao = pd.concat(
    [
        gan_loi(trung, "ma_trung"),
        gan_loi(thieu, "thieu_du_lieu"),
        gan_loi(bat_thuong, "chieu_dai_bat_thuong"),
    ],
    ignore_index=True,
)

print("\nBáo cáo lỗi tổng hợp:")
print(bao_cao)

bao_cao.to_csv("bao_cao_loi.csv", index=False, encoding="utf-8-sig")
print("\nĐã xuất", len(bao_cao), "dòng lỗi vào bao_cao_loi.csv")

mau_chuan = ["do", "den", "xanh", "vang", "trang"]
sai_mau = bom[~bom["mau_day"].isin(mau_chuan) & bom["mau_day"].notna()]
print("\nMàu dây không chuẩn:")
print(sai_mau)

tiet_dien_chuan = [0.5, 0.75, 1.0, 1.25, 2.0]
sai_tiet_dien = bom[~bom["tiet_dien"].isin(tiet_dien_chuan) & bom["tiet_dien"].notna()]
print("\nTiết diện không chuẩn:")
print(sai_tiet_dien)

print("\nThống kê theo màu dây:")
print(bom.groupby("mau_day")["chieu_dai_mm"].agg(["count", "mean"]))