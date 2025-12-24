#IMPOR TOOLS
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression # Ini otak AI-nya
# --- 1. SIAPKAN DATA  ---
# DATABASE KARYAWAN DAN GAJI
data_karyawan = {
    'Nama': ['Andi', 'Budi', 'Caca', 'Deni', 'Euis', 'Fafa', 'Gigil'],
    'Pengalaman': [1, 3, 5, 2, 8, 10, 4],
    'Gaji': [5, 8, 12, 6, 18, 25, 10]
}
tabel_nilai = pd.DataFrame(data_karyawan)

#DEFINISI FUNGSI
#Definisi Fungsi
def cek_level(Pengalaman):
  if Pengalaman >= 5:
    return "Senior"
  else:
    return "Junior"

#HASIL PEMERIKSAAN
print("-- HASIL PEMERIKSAAN--")
list_nama = tabel_nilai['Nama'].tolist()
list_pengalaman = tabel_nilai['Pengalaman'].tolist()
for nama, tahun in zip(list_nama, list_pengalaman):
    level = cek_level(tahun) # Cek level berdasarkan tahun
    print(f"{nama} ({tahun} Tahun) adalah {level}")

#GRAFIK
print("-GRAFIK-")
plt.figure(figsize=(8, 5)) # Mengatur ukuran gambar biar lega

plt.bar(tabel_nilai['Nama'], tabel_nilai['Gaji'], color='Green')

plt.title("Gaji Karyawan")
plt.xlabel("Nama")
plt.ylabel("Gaji")
plt.show()

#MODEL AI
X = tabel_nilai[['Pengalaman']]
y = tabel_nilai['Gaji']
model = LinearRegression()

model.fit(X, y)

print("✅ Model sudah selesai belajar!")
gaji_test = [[15]]
prediksi_ai = model.predict(gaji_test)[0]
nilai_akhir = max(prediksi_ai, 5)

print(f"Prediksi Murni AI : {prediksi_ai:.2f}")
print(f"Prediksi Logis    : {nilai_akhir:.2f}")

plt.scatter(X, y, color='blue', label='Data Asli')
plt.plot(X, model.predict(X), color='red', label='Garis Pola AI') # Garis hasil belajar AI
plt.xlabel('Pengalmanan')
plt.ylabel('Gaji')
plt.title('Hubungan Pengalaman dengan Gaji')
plt.legend()
plt.show()