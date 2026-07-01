# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 4 : AUTOMATED ANTIBIOGRAM GENERATION
# ==========================================================

import pandas as pd
import os

# ==========================================================
# FILE
# ==========================================================

INPUT_FILE = "output/QC_Data.xlsx"

OUTPUT_FILE = "output/Antibiogram.xlsx"

REPORT_FILE = "output/Antibiogram_Report.txt"

# ==========================================================
# CEK FILE
# ==========================================================

if not os.path.exists(INPUT_FILE):

    print("ERROR : QC_Data.xlsx tidak ditemukan")

    exit()

print("="*60)
print("STEP 4 : AUTOMATED ANTIBIOGRAM")
print("="*60)

# ==========================================================
# MEMBACA DATA
# ==========================================================

df = pd.read_excel(INPUT_FILE)

# ==========================================================
# MENGHITUNG ANTIBIOGRAM
# ==========================================================

hasil = []

for (organisme, antibiotik), group in df.groupby(
    ["Organisme", "Antibiotik"]
):

    total = len(group)

    s = (group["Interpretasi"] == "S").sum()

    i = (group["Interpretasi"] == "I").sum()

    r = (group["Interpretasi"] == "R").sum()

    hasil.append({

        "Organisme": organisme,

        "Antibiotik": antibiotik,

        "Total Isolat": total,

        "Sensitive (S)": s,

        "Intermediate (I)": i,

        "Resistant (R)": r,

        "% Sensitive": round(s/total*100,2),

        "% Intermediate": round(i/total*100,2),

        "% Resistant": round(r/total*100,2)

    })

antibiogram = pd.DataFrame(hasil)

# ==========================================================
# URUTKAN
# ==========================================================

antibiogram = antibiogram.sort_values(
    by=[
        "Organisme",
        "% Resistant"
    ],
    ascending=[
        True,
        False
    ]
)

# ==========================================================
# SIMPAN EXCEL
# ==========================================================

antibiogram.to_excel(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# REPORT
# ==========================================================

with open(REPORT_FILE, "w", encoding="utf-8") as f:

    f.write("ANTIBIOGRAM REPORT\n")

    f.write("="*60+"\n\n")

    f.write(f"Jumlah Organisme : {df['Organisme'].nunique()}\n")

    f.write(f"Jumlah Antibiotik : {df['Antibiotik'].nunique()}\n")

    f.write(f"Total Kultur : {len(df)}\n\n")

    f.write("Jumlah Kombinasi Organisme-Antibiotik : ")

    f.write(str(len(antibiogram)))

# ==========================================================
# OUTPUT
# ==========================================================

print()

print("Jumlah Organisme :",df["Organisme"].nunique())

print("Jumlah Antibiotik :",df["Antibiotik"].nunique())

print()

print("Antibiogram.xlsx berhasil dibuat")

print("Antibiogram_Report.txt berhasil dibuat")

print()

print("STEP 4 SELESAI")