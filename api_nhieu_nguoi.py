import json
import requests
danh_sach = []

for so in range(1,6):
    url = f"https://jsonplaceholder.typicode.com/users/{so}"
    try:
        phan_hoi=requests.get(url, timeout=30)
        phan_hoi.raise_for_status()
        du_lieu = phan_hoi.json()
    except requests.exceptions.RequestException as loi:
        print(f"Người dùng {so}: không gọi được API:", loi)   
    else:
        print(f"{so}. {du_lieu['name']} - {du_lieu['email']}")  
        danh_sach.append({"ten": du_lieu["name"], "email": du_lieu["email"]})
    
with open("danh_sach.json", "w", encoding="utf-8") as f:
    json.dump(danh_sach, f, ensure_ascii=False, indent=2)
print("Đã lưu", len(danh_sach), "người dùng vào danh_sach.json")       