# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 5 : RESISTANCE ANALYSIS
# Revised Version
# ==========================================================

import pandas as pd
import os

INPUT_FILE = "output/Antibiogram.xlsx"
OUTPUT_FILE = "output/Resistance_Analysis.xlsx"
REPORT_FILE = "output/Resistance_Report.txt"

if not os.path.exists(INPUT_FILE):
    print("ERROR : Antibiogram.xlsx tidak ditemukan")
    exit()

print("="*60)
print("STEP 5 : RESISTANCE ANALYSIS")
print("="*60)

# ==========================================================
# MEMBACA DATA
# ==========================================================

df = pd.read_excel(INPUT_FILE)

# ==========================================================
# TOP RESISTANT ANTIBIOTICS
# ==========================================================

most_resistant = (
    df.groupby("Antibiotik", as_index=False)["% Resistant"]
      .mean()
      .sort_values("% Resistant", ascending=False)
)

# ==========================================================
# TOP SENSITIVE ANTIBIOTICS
# ==========================================================

most_sensitive = (
    df.groupby("Antibiotik", as_index=False)["% Sensitive"]
      .mean()
      .sort_values("% Sensitive", ascending=False)
)

# ==========================================================
# ORGANISM RESISTANCE
# ==========================================================

organism_resistance = (
    df.groupby("Organisme", as_index=False)["% Resistant"]
      .mean()
      .sort_values("% Resistant", ascending=False)
)

# ==========================================================
# HEATMAP DATA
# ==========================================================

heatmap_data = (
    df[["Organisme","Antibiotik","% Resistant"]]
    .copy()
)

# ==========================================================
# SIR DISTRIBUTION
# ==========================================================

sir_distribution = (
    df.groupby("Antibiotik", as_index=False)
      .agg({
          "Sensitive (S)":"sum",
          "Intermediate (I)":"sum",
          "Resistant (R)":"sum"
      })
)

# ==========================================================
# EXPORT EXCEL
# ==========================================================

with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    most_resistant.to_excel(
        writer,
        sheet_name="Most Resistant",
        index=False
    )

    most_sensitive.to_excel(
        writer,
        sheet_name="Most Sensitive",
        index=False
    )

    organism_resistance.to_excel(
        writer,
        sheet_name="Organism Resistance",
        index=False
    )

    heatmap_data.to_excel(
        writer,
        sheet_name="Heatmap Data",
        index=False
    )

    sir_distribution.to_excel(
        writer,
        sheet_name="SIR Distribution",
        index=False
    )

# ==========================================================
# REPORT
# ==========================================================

with open(REPORT_FILE,"w",encoding="utf-8") as f:

    f.write("RESISTANCE ANALYSIS REPORT\n")
    f.write("="*50+"\n\n")

    f.write(f"Jumlah Organisme : {df['Organisme'].nunique()}\n")
    f.write(f"Jumlah Antibiotik : {df['Antibiotik'].nunique()}\n\n")

    f.write("TOP 5 RESISTANT ANTIBIOTICS\n")
    f.write(str(most_resistant.head()))

    f.write("\n\nTOP 5 SENSITIVE ANTIBIOTICS\n")
    f.write(str(most_sensitive.head()))

print()
print("Resistance_Analysis.xlsx berhasil dibuat")
print("Resistance_Report.txt berhasil dibuat")
print()
print("STEP 5 SELESAI")