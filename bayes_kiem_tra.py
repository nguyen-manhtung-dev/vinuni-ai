ty_le_loi = 0.02
bat_dung = 0.95
bao_nham = 0.05

tu_so = bat_dung * ty_le_loi
mau_so = tu_so + bao_nham * (1 - ty_le_loi)
xac_suat = tu_so / mau_so

print(f"Kha nang loi that khi may bao loi: {xac_suat:.1%}")
