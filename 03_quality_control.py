# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 3 : QUALITY CONTROL
# ==========================================================

import pandas as pd
import os

INPUT = "output/Cleaned_Data.xlsx"

OUTPUT = "output/QC_Data.xlsx"

REPORT = "output/Quality_Control_Report.txt"

if not os.path.exists(INPUT):

    print("ERROR")

    print("Cleaned_Data.xlsx tidak ditemukan.")

    exit()

print("="*60)

print("STEP 3 : QUALITY CONTROL")

print("="*60)

df = pd.read_excel(INPUT)

# ==========================================================
# CEK INTERPRETASI
# ==========================================================

valid_sir = ["S","I","R"]

sir_error = df[~df["Interpretasi"].isin(valid_sir)]

# ==========================================================
# CEK UMUR
# ==========================================================

umur_error = df[
    (df["Umur"]<0) |
    (df["Umur"]>120)
]

# ==========================================================
# CEK TANGGAL
# ==========================================================

tanggal_error = df[
    df["Tanggal Kultur"]<
    df["Tanggal Masuk"]
]

# ==========================================================
# CEK MRSA
# ==========================================================

mrsa_error = df[
    (df["MRSA"]=="Ya") &
    (df["Organisme"]!="Staphylococcus aureus")
]

# ==========================================================
# CEK ESBL
# ==========================================================

esbl_error = df[
    (df["ESBL"]=="Ya") &
    (~df["Organisme"].isin([
        "Escherichia coli",
        "Klebsiella pneumoniae"
    ]))
]

# ==========================================================
# CEK CARBAPENEMASE
# ==========================================================

carba_error = df[
    (df["Carbapenemase"]=="Ya") &
    (df["Antibiotik"]!="Meropenem")
]

# ==========================================================
# HITUNG QUALITY SCORE
# ==========================================================

total_error = (
len(sir_error)+
len(umur_error)+
len(tanggal_error)+
len(mrsa_error)+
len(esbl_error)+
len(carba_error)
)

score = round(
(1-total_error/len(df))*100,
2
)

# ==========================================================
# EXPORT
# ==========================================================

df.to_excel(OUTPUT,index=False)

# ==========================================================
# REPORT
# ==========================================================

with open(REPORT,"w") as f:

    f.write("QUALITY CONTROL REPORT\n\n")

    f.write(f"Jumlah Data : {len(df)}\n")

    f.write(f"Interpretasi Error : {len(sir_error)}\n")

    f.write(f"Umur Error : {len(umur_error)}\n")

    f.write(f"Tanggal Error : {len(tanggal_error)}\n")

    f.write(f"MRSA Error : {len(mrsa_error)}\n")

    f.write(f"ESBL Error : {len(esbl_error)}\n")

    f.write(f"Carbapenemase Error : {len(carba_error)}\n\n")

    f.write(f"Quality Score : {score}%")

print()

print("Quality Score :",score,"%")

print()

print("QC_Data.xlsx berhasil dibuat")

print("Quality_Control_Report.txt berhasil dibuat")