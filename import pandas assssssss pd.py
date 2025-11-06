import pandas as pd
import matplotlib.pyplot as plt

# === 1. Baca Data dari Excel ===
df = pd.read_excel(" Wisudawannnnnnnn Kel 3 fix.xlsx ")

# === 2. Tambahkan Kolom Grade Berdasarkan IPK ===
def tentukan_grade(ipk):
    if ipk >= 3.75:
        return "A"
    elif ipk >= 3.50:
        return "B+"
    elif ipk >= 3.00:
        return "B"
    elif ipk >= 2.50:
        return "C"
    else:
        return "D"

df["Grade"] = df["IPK"].apply(tentukan_grade)

# === 3. Tambahkan Kolom Predikat Wisuda ===
def tentukan_predikat(ipk, lama_studi):
    if ipk >= 3.75 and lama_studi <= 8:
        return "Cumlaude (Dengan Pujian)"
    elif ipk >= 3.50 and lama_studi <= 9:
        return "Sangat Memuaskan"
    elif ipk >= 3.00:
        return "Memuaskan"
    else:
        return "Cukup"

df["Predikat"] = df.apply(lambda x: tentukan_predikat(x["IPK"], x["Lama Studi (Semester)"]), axis=1)

# === 4. Tampilkan Data Hasil ===
print("\n=== Data Hasil Analisis Wisuda ===")
print(df)

# === 5. Simpan ke File Baru ===
df.to_excel("rekap_wisuda_final.xlsx", index=False)
print("\nData berhasil disimpan ke file: rekap_wisuda_final.xlsx")

# === 6. (Opsional) Visualisasi Data ===
# Grafik jumlah wisudawan per program studi
df["Program Studi"].value_counts().plot(kind="bar", title="Jumlah Wisudawan per Program Studi")
plt.xlabel("Program Studi")
plt.ylabel("Jumlah Wisudawan")
plt.show()

# Grafik distribusi predikat wisuda
df["Predikat"].value_counts().plot(kind="pie", autopct="%1.1f%%", title="Distribusi Predikat Wisuda")
plt.ylabel("")  # Hilangkan label sumbu Y
plt.show()
