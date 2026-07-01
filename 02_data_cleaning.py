# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 2 : DATA CLEANING & STANDARDIZATION
# ==========================================================

import pandas as pd
import os

# ==========================================================
# FILE INPUT
# ==========================================================

INPUT_FILE = "output/Imported_Data.xlsx"

OUTPUT_FILE = "output/Cleaned_Data.xlsx"

REPORT_FILE = "output/Cleaning_Report.txt"

# ==========================================================
# CEK FILE
# ==========================================================

if not os.path.exists(INPUT_FILE):
    print("ERROR : Imported_Data.xlsx tidak ditemukan!")
    exit()

print("="*60)
print("STEP 2 : DATA CLEANING")
print("="*60)

# ==========================================================
# MEMBACA DATA
# ==========================================================

df = pd.read_excel(INPUT_FILE)

jumlah_awal = len(df)

# ==========================================================
# CEK MISSING VALUE
# ==========================================================

missing_awal = df.isnull().sum()

# ==========================================================
# HAPUS BARIS KOSONG
# ==========================================================

df = df.dropna(how="all")

# ==========================================================
# HAPUS DUPLIKASI
# ==========================================================

duplikasi = df.duplicated().sum()

df = df.drop_duplicates()

# ==========================================================
# STANDARDISASI ORGANISME
# ==========================================================

organisme_dict = {
    "E coli":"Escherichia coli",
    "E. coli":"Escherichia coli",
    "e coli":"Escherichia coli",
    "S aureus":"Staphylococcus aureus",
    "S. aureus":"Staphylococcus aureus",
    "K pneumoniae":"Klebsiella pneumoniae",
    "K. pneumoniae":"Klebsiella pneumoniae",
    "P aeruginosa":"Pseudomonas aeruginosa",
    "A baumannii":"Acinetobacter baumannii"
}

df["Organisme"] = df["Organisme"].replace(organisme_dict)

# ==========================================================
# STANDARDISASI ANTIBIOTIK
# ==========================================================

antibiotik_dict = {
    "MEROPENEM":"Meropenem",
    "mero":"Meropenem",
    "ceftriaxone":"Ceftriaxone",
    "cipro":"Ciprofloxacin",
    "vanco":"Vancomycin"
}

df["Antibiotik"] = df["Antibiotik"].replace(antibiotik_dict)

# ==========================================================
# STANDARDISASI INTERPRETASI
# ==========================================================

sir_dict = {
    "Sensitive":"S",
    "Susceptible":"S",
    "Intermediate":"I",
    "Resistant":"R"
}

df["Interpretasi"] = df["Interpretasi"].replace(sir_dict)

# ==========================================================
# STANDARDISASI YA / TIDAK
# ==========================================================

yesno = {
    "YES":"Ya",
    "Yes":"Ya",
    "Y":"Ya",
    "NO":"Tidak",
    "No":"Tidak",
    "N":"Tidak"
}

kolom_binary = [
    "ESBL",
    "MRSA",
    "Carbapenemase",
    "MDR",
    "First Isolate"
]

for kolom in kolom_binary:
    df[kolom] = df[kolom].replace(yesno)

# ==========================================================
# KONVERSI TIPE DATA
# ==========================================================

df["Tanggal Masuk"] = pd.to_datetime(df["Tanggal Masuk"], errors="coerce")

df["Tanggal Kultur"] = pd.to_datetime(df["Tanggal Kultur"], errors="coerce")

df["Umur"] = pd.to_numeric(df["Umur"], errors="coerce")

# ==========================================================
# HAPUS DATA PENTING YANG KOSONG
# ==========================================================

df = df.dropna(subset=[
    "Patient ID",
    "Specimen ID",
    "Organisme",
    "Antibiotik",
    "Interpretasi"
])

# ==========================================================
# CEK MISSING SETELAH CLEANING
# ==========================================================

missing_akhir = df.isnull().sum()

jumlah_akhir = len(df)

# ==========================================================
# SIMPAN DATA
# ==========================================================

df.to_excel(OUTPUT_FILE, index=False)

# ==========================================================
# MEMBUAT REPORT
# ==========================================================

with open(REPORT_FILE, "w", encoding="utf-8") as f:

    f.write("DATA CLEANING REPORT\n")
    f.write("="*50+"\n\n")

    f.write(f"Jumlah Data Awal : {jumlah_awal}\n")
    f.write(f"Jumlah Data Akhir : {jumlah_akhir}\n")
    f.write(f"Duplikasi : {duplikasi}\n\n")

    f.write("MISSING VALUE SEBELUM CLEANING\n")
    f.write(str(missing_awal))

    f.write("\n\n")

    f.write("MISSING VALUE SETELAH CLEANING\n")
    f.write(str(missing_akhir))

# ==========================================================
# OUTPUT
# ==========================================================

print()

print("Jumlah data awal        :", jumlah_awal)
print("Jumlah data akhir       :", jumlah_akhir)
print("Data duplikat           :", duplikasi)

print()

print("Cleaned_Data.xlsx berhasil dibuat")

print("Cleaning_Report.txt berhasil dibuat")

print()

print("DATA CLEANING SELESAI")