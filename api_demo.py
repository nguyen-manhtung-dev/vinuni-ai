import json
import requests

url = "https://jsonplaceholder.typicode.com/users/2"

try:
    phan_hoi = requests.get(url, timeout=30)
    phan_hoi.raise_for_status()
    du_lieu = phan_hoi.json()
except requests.exceptions.RequestException as loi:
    print("Không gọi được API:", loi)
else:
    print("Tên:", du_lieu["name"])
    print("Email:", du_lieu["email"])
    with open("nguoi_dung.json", "w", encoding="utf-8") as f:
        json.dump(du_lieu, f, ensure_ascii=False, indent=2)
    print("Đã lưu vào nguoi_dung.json")