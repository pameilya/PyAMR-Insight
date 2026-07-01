# ============================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 1 : DATA ACQUISITION
# Author : Putri Ameilya Wijayanti
# ============================================================

import pandas as pd
import os
from datetime import datetime

# ============================================================
# NAMA FILE
# ============================================================

FILE_NAME = "Dummy_AMR_Data_Expanded_50.xlsx"

print("="*70)
print(" AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD")
print(" STEP 1 : DATA ACQUISITION")
print("="*70)

# ============================================================
# CEK APAKAH FILE ADA
# ============================================================

if not os.path.exists(FILE_NAME):
    print("\nERROR")
    print(f"File '{FILE_NAME}' tidak ditemukan.")
    print("Pastikan file berada pada folder yang sama dengan script.")
    exit()

# ============================================================
# MEMBACA FILE
# ============================================================

try:
    df = pd.read_excel(FILE_NAME)
    print("\n✓ File berhasil dibaca.")
except Exception as e:
    print("\nERROR membaca file")
    print(e)
    exit()

# ============================================================
# INFORMASI UMUM
# ============================================================

print("\n" + "="*70)
print("INFORMASI DATASET")
print("="*70)

print("Nama File           :", FILE_NAME)
print("Jumlah Data         :", len(df))
print("Jumlah Variabel     :", len(df.columns))

# ============================================================
# NAMA KOLOM
# ============================================================

print("\nDaftar Variabel")

for i,col in enumerate(df.columns,1):
    print(f"{i:2d}. {col}")

# ============================================================
# TIPE DATA
# ============================================================

print("\n" + "="*70)
print("TIPE DATA")
print("="*70)

print(df.dtypes)

# ============================================================
# KONVERSI TANGGAL
# ============================================================

tanggal = ["Tanggal Masuk","Tanggal Kultur"]

for t in tanggal:
    if t in df.columns:
        df[t] = pd.to_datetime(df[t], errors="coerce")

# ============================================================
# MISSING VALUE
# ============================================================

print("\n" + "="*70)
print("MISSING VALUE")
print("="*70)

missing = df.isnull().sum()

print(missing)

# ============================================================
# DUPLIKASI
# ============================================================

print("\n" + "="*70)
print("DUPLIKASI")
print("="*70)

duplicate = df.duplicated().sum()

print("Jumlah Data Duplikat :", duplicate)

# ============================================================
# RINGKASAN DATA
# ============================================================

print("\n" + "="*70)
print("RINGKASAN DATA")
print("="*70)

print("Jumlah Pasien Unik      :", df["Patient ID"].nunique())
print("Jumlah Admission ID     :", df["Admission ID"].nunique())
print("Jumlah Specimen         :", df["Specimen ID"].nunique())
print("Jumlah Organisme        :", df["Organisme"].nunique())
print("Jumlah Antibiotik       :", df["Antibiotik"].nunique())

print("\nRentang Tanggal Kultur")

print(df["Tanggal Kultur"].min())
print("sampai")
print(df["Tanggal Kultur"].max())

# ============================================================
# DISTRIBUSI ORGANISME
# ============================================================

print("\n" + "="*70)
print("10 ORGANISME TERBANYAK")
print("="*70)

print(df["Organisme"].value_counts())

# ============================================================
# DISTRIBUSI ANTIBIOTIK
# ============================================================

print("\n" + "="*70)
print("ANTIBIOTIK")
print("="*70)

print(df["Antibiotik"].value_counts())

# ============================================================
# DISTRIBUSI INTERPRETASI
# ============================================================

print("\n" + "="*70)
print("INTERPRETASI AST")
print("="*70)

print(df["Interpretasi"].value_counts())

# ============================================================
# STATISTIK UMUR
# ============================================================

print("\n" + "="*70)
print("STATISTIK UMUR")
print("="*70)

print(df["Umur"].describe())

# ============================================================
# MEMBUAT FOLDER OUTPUT
# ============================================================

OUTPUT_FOLDER = "output"

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ============================================================
# SIMPAN DATA
# ============================================================

output_excel = os.path.join(
    OUTPUT_FOLDER,
    "Imported_Data.xlsx"
)

df.to_excel(output_excel,index=False)

# ============================================================
# MEMBUAT REPORT
# ============================================================

report = os.path.join(
    OUTPUT_FOLDER,
    "Import_Report.txt"
)

with open(report,"w",encoding="utf-8") as f:

    f.write("AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD\n")
    f.write("STEP 1 : DATA ACQUISITION\n")
    f.write("="*60+"\n")

    f.write(f"Tanggal Analisis : {datetime.now()}\n\n")

    f.write(f"Jumlah Data : {len(df)}\n")
    f.write(f"Jumlah Variabel : {len(df.columns)}\n")
    f.write(f"Jumlah Pasien : {df['Patient ID'].nunique()}\n")
    f.write(f"Jumlah Organisme : {df['Organisme'].nunique()}\n")
    f.write(f"Jumlah Antibiotik : {df['Antibiotik'].nunique()}\n")
    f.write(f"Duplikasi : {duplicate}\n\n")

    f.write("Missing Value\n")
    f.write(str(missing))

print("\n" + "="*70)
print("DATA BERHASIL DIIMPORT")
print("="*70)

print("Output Excel")
print(output_excel)

print("\nOutput Report")
print(report)

print("\nSELESAI")