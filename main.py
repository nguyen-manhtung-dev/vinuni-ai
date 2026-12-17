import json

def tinh_trung_binh(diem):
    if len(diem) == 0:
        return 0
    return sum(diem) / len(diem)

with open("diem.json", "r", encoding="utf-8") as f:
    du_lieu = json.load(f)
ket_qua = []    
for mon in du_lieu["cac_mon"]:
    trung_binh = tinh_trung_binh(mon["diem"])
    print("Môn:", mon["mon_hoc"], "- Điểm trung bình:", trung_binh)
    ket_qua.append({"mon_hoc": mon["mon_hoc"], "trung_binh": trung_binh})
with open("ket_qua.json", "w", encoding="utf-8") as f:
    json.dump(ket_qua, f, ensure_ascii=False, indent=2)
