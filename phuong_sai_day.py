# Nạp thư viện NumPy, đặt tên ngắn là np để gõ nhanh
import numpy as np

# Số đo chiều dài (mm) của 10 sợi dây máy A cắt, giả lập
may_a = np.array([498, 502, 500, 497, 503, 500, 499, 501, 500, 500])
# Số đo của máy B: cũng quanh 500 nhưng dao động mạnh hơn
may_b = np.array([490, 510, 495, 505, 500, 488, 512, 500, 493, 507])

# Lặp qua từng máy: ten là tên máy, so_do là dãy số đo của máy đó
for ten, so_do in [("May A", may_a), ("May B", may_b)]:
    print(ten)
    # mean(): trung bình cộng của các số đo
    print(f"  Trung binh:      {so_do.mean():.1f} mm")
    # var(): phương sai, đo mức dao động (đơn vị mm bình phương)
    print(f"  Phuong sai:      {so_do.var():.1f}")
    # std(): độ lệch chuẩn, căn bậc hai của phương sai, đơn vị lại là mm
    print(f"  Do lech chuan:   {so_do.std():.2f} mm")
    # Nạp thư viện pandas, đặt tên ngắn là pd
import pandas as pd

# Cùng dữ liệu máy A nhưng tính phương sai bằng pandas
print("pandas May A:", pd.Series(may_a).var())
# Cùng dữ liệu máy B, tính bằng pandas để so với NumPy ở trên
print("pandas May B:", pd.Series(may_b).var())
# Dữ liệu đo chiều dài dây của máy A
may_a = [498,502,500,497,503,500,499,501,500,500]
# Dữ liệu đo chiều dài dây của máy B
may_b = [490,510,495,505,500,488,512,500,493,507]
# Khởi tạo biến đếm số dây nằm ngoài dung sai
dem_A = 0
dem_B = 0
# Kiểm tra từng dây máy A
for so in may_a :
    if abs(so - 500) > 8 :
        dem_A += 1
# Kiểm tra từng dây máy B
for so in may_b :
    if abs(so - 500) > 8 :
        dem_B += 1
# In kết quả
print("Máy A:", dem_A, "dây nằm ngoài dung sai")
print("Máy B:", dem_B, "dây nằm ngoài dung sai")
