import numpy as np
import pandas as pd
diem = np.array([8,7,9,6,10])
print("Trung bình:", diem.mean())
print("Cao nhất:", diem.max())
print("Thấp nhất:", diem.min())
print("Cộng thêm 1 cho tất cả:", diem + 1)
bang = pd.DataFrame({
    "mon_hoc": ["python", "toan", "tieng_anh"],
    "diem": [8.0, 9.0, 7.5],
})
print(bang)
print("Điểm trung bình các môn:", bang["diem"].mean())

bang["xep_loai"] = ["gioi" if d >= 8 else "kha" for d in bang["diem"]]
print(bang)
mon_gioi = bang[bang["diem"] >= 8]
print("Các môn từ 8 điểm trở lên:")
print(mon_gioi)

bang.to_csv("bang_diem.csv", index=False)
print("Đã lưu bang_diem.csv")

doc_lai = pd.read_csv("bang_diem.csv")
print(doc_lai)