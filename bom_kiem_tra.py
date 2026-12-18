import pandas as pd
import numpy as np

bom = pd.DataFrame({
    "ma_linh_kien": ["W001", "W002", "W003", "W002", "W005", "W006"],
    "mau_day": ["do", "den", "xanh", "den", "vang", "trang"],
    "tiet_dien": [0.5, 0.75, np.nan, 0.75, 1.25, 0.5],
    "chieu_dai_mm": [450, 320, 280, 320, 1500, 95],
})
print("Bảng BOM giả lập:")
print(bom)

print("\nMã linh kiện bị trùng:")
print(bom[bom.duplicated("ma_linh_kien", keep=False)])

print("\nDòng thiếu tiết diện:")
print(bom[bom["tiet_dien"].isna()])

print("\nChiều dài bất thường (trên 1000mm hoặc dưới 100mm):")
print(bom[(bom["chieu_dai_mm"] > 1000) | (bom["chieu_dai_mm"] < 100)])