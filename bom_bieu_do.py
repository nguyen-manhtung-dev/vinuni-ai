import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ket_noi = sqlite3.connect("bom.db")

theo_nha_cung_cap = pd.read_sql(
    "SELECT nha_cung_cap.nha_cung_cap, SUM(bom.chieu_dai_mm) AS tong_chieu_dai_mm "
    "FROM bom JOIN nha_cung_cap "
    "ON bom.ma_linh_kien = nha_cung_cap.ma_linh_kien "
    "GROUP BY nha_cung_cap.nha_cung_cap "
    "ORDER BY tong_chieu_dai_mm DESC", ket_noi)
print(theo_nha_cung_cap)

plt.bar(theo_nha_cung_cap["nha_cung_cap"], theo_nha_cung_cap["tong_chieu_dai_mm"])
plt.title("Tong chieu dai day theo nha cung cap")
plt.ylabel("mm")
plt.savefig("bieu_do_nha_cung_cap.png")
plt.close()
print("Da luu bieu_do_nha_cung_cap.png")


theo_mau = pd.read_sql(
    "SELECT mau_day, COUNT(*) AS so_day FROM bom GROUP BY mau_day ORDER BY so_day DESC",
    ket_noi)
print(theo_mau)

plt.bar(theo_mau["mau_day"], theo_mau["so_day"])
plt.title("So day theo mau")
plt.ylabel("so day")
plt.savefig("bieu_do_mau_day.png")
plt.close()
print("Da luu bieu_do_mau_day.png")

tat_ca = pd.read_sql("SELECT ma_linh_kien, chieu_dai_mm FROM bom", ket_noi)
sap_xep = tat_ca.sort_values("chieu_dai_mm")
plt.barh(sap_xep["ma_linh_kien"], sap_xep["chieu_dai_mm"])
plt.title("Chieu dai tung day (mm)")
plt.xlabel("mm")
plt.savefig("bieu_do_chieu_dai.png")
plt.close()
print("Da luu bieu_do_chieu_dai.png")
ket_noi.close()
