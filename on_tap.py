import json
# Tạo từ điển lưu điểm 3 môn
diem = {
    "python" : 8,
    "SQL" : 7,
    "Toan" : 9
}
# Ghi dữ liệu vào file JSON
with open("on_tap_diem.json","w",encoding="utf-8") as file:
    json.dump(diem,file,ensure_ascii=False,indent=4)
# Đọc dữ liệu từ file JSON
with open("on_tap_diem.json","r",encoding="utf-8") as file:
    du_lieu = json.load(file)
# Tính điểm trung bình
diem_trung_binh = sum(du_lieu.values()) / len(du_lieu)
# In kết quả
print("Điểm trung bình:",diem_trung_binh)
import requests
# Hàm lấy thông tin người dùng từ API
def lay_thong_tin_nguoi_dung(user_id):
    # Địa chỉ API
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        #Gửi yêu cầu đến API
        response = requests.get(url,timeout=120)
        #kiểm tra lỗi HTTP
        response.raise_for_status()
        #Chuyển dữ liệu JSON thành dict
        user = response.json()
         # In thông tin người dùng
        print("Tên:", user["name"])
        print("Email:", user["email"])
        print("Thành phố:", user["address"]["city"])

    except requests.exceptions.HTTPError:
        # Xử lý trường hợp không tìm thấy người dùng
        if response.status_code == 404:
            print(f"Lỗi 404: Không tìm thấy người dùng {user_id}")
        else:
            print("Lỗi HTTP:", response.status_code)

    except requests.exceptions.RequestException as e:
        # Xử lý lỗi kết nối Internet hoặc API
        print("Lỗi kết nối:", e)
# Gọi hàm với người dùng số 3, rồi thử số 9999 không tồn tại
lay_thong_tin_nguoi_dung(3)
lay_thong_tin_nguoi_dung(9999)        
import pandas as pd
# Đọc dữ liệu từ file CSV
df = pd.read_csv("bom_sach.csv")
# In dữ liệu
print("\n=== Dữ liệu ban đầu===")
print(df)
# Lọc dây màu đỏ
day_do = df[df["mau_day"] == "do"]
print("\n=== Các dây màu đỏ ===")
print(day_do)
# Lọc dây dài hơn 500mm
day_dai = df[df["chieu_dai_mm"] > 500]
# Xuất dữ liệu ra file CSV mới
day_dai.to_csv("on_tap_dai.csv",index=False)
print("\n=== Các dây dài hơn 500mm ===")
print(day_dai)

print("\nDa xuat file on_tap_dai.csv thanh cong!")


