# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 8 : EARLY WARNING SYSTEM
# Revised Version
# ==========================================================

import pandas as pd
import os
from datetime import datetime

# ==========================================================
# CONFIGURATION
# ==========================================================

INPUT_FILE = "output/Resistance_Analysis.xlsx"
OUTPUT_FILE = "output/Warning_Report.xlsx"
REPORT_FILE = "output/Warning_Report.txt"

# Threshold Resistance (%)
LOW_THRESHOLD = 20
HIGH_THRESHOLD = 50
CRITICAL_THRESHOLD = 70

# ==========================================================
# CHECK FILE
# ==========================================================

if not os.path.exists(INPUT_FILE):
    print("ERROR : Resistance_Analysis.xlsx tidak ditemukan")
    exit()

print("=" * 60)
print("STEP 8 : EARLY WARNING SYSTEM")
print("=" * 60)

# ==========================================================
# READ DATA
# ==========================================================

df = pd.read_excel(
    INPUT_FILE,
    sheet_name="Most Resistant"
)

print("Data berhasil dibaca.")

# ==========================================================
# DETERMINE RISK LEVEL
# ==========================================================

risk_level = []
recommendation = []

for resistance in df["% Resistant"]:

    if resistance >= CRITICAL_THRESHOLD:

        risk_level.append("Critical")

        recommendation.append(
            "Immediate PPRA review and restrict empirical antibiotic use."
        )

    elif resistance >= HIGH_THRESHOLD:

        risk_level.append("High")

        recommendation.append(
            "Review empirical therapy and strengthen antimicrobial stewardship."
        )

    elif resistance >= LOW_THRESHOLD:

        risk_level.append("Moderate")

        recommendation.append(
            "Continue routine surveillance."
        )

    else:

        risk_level.append("Low")

        recommendation.append(
            "Maintain current monitoring."
        )

df["Risk Level"] = risk_level
df["Recommendation"] = recommendation

# ==========================================================
# SORT BY RISK
# ==========================================================

risk_order = {
    "Critical": 1,
    "High": 2,
    "Moderate": 3,
    "Low": 4
}

df["Sort"] = df["Risk Level"].map(risk_order)

df = df.sort_values(
    by=["Sort", "% Resistant"],
    ascending=[True, False]
)

df.drop(columns="Sort", inplace=True)

# ==========================================================
# EXPORT EXCEL
# ==========================================================

df.to_excel(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

critical = df[df["Risk Level"] == "Critical"]
high = df[df["Risk Level"] == "High"]
moderate = df[df["Risk Level"] == "Moderate"]
low = df[df["Risk Level"] == "Low"]

# ==========================================================
# EXPORT TXT REPORT
# ==========================================================

with open(REPORT_FILE, "w", encoding="utf-8") as report:

    report.write("=" * 60 + "\n")
    report.write("EARLY WARNING SYSTEM REPORT\n")
    report.write("=" * 60 + "\n\n")

    report.write(
        f"Generated : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n"
    )

    report.write(f"Total Antibiotics : {len(df)}\n\n")

    report.write("SUMMARY\n")
    report.write("-" * 40 + "\n")

    report.write(f"Critical : {len(critical)}\n")
    report.write(f"High     : {len(high)}\n")
    report.write(f"Moderate : {len(moderate)}\n")
    report.write(f"Low      : {len(low)}\n\n")

    report.write("HIGH PRIORITY ANTIBIOTICS\n")
    report.write("-" * 40 + "\n")

    warning = df[df["Risk Level"].isin(["Critical", "High"])]

    if warning.empty:

        report.write("No antibiotics exceed the warning threshold.\n")

    else:

        for _, row in warning.iterrows():

            report.write(
                f"{row['Antibiotik']} | "
                f"{row['% Resistant']:.1f}% | "
                f"{row['Risk Level']}\n"
            )

    report.write("\n")
    report.write("=" * 60 + "\n")
    report.write("End of Report\n")

# ==========================================================
# DISPLAY SUMMARY
# ==========================================================

print()

print("SUMMARY")
print("-" * 40)

print(f"Total Antibiotics : {len(df)}")
print(f"Critical          : {len(critical)}")
print(f"High              : {len(high)}")
print(f"Moderate          : {len(moderate)}")
print(f"Low               : {len(low)}")

print()

print("Warning_Report.xlsx berhasil dibuat")
print("Warning_Report.txt berhasil dibuat")

print()

print("=" * 60)
print("STEP 8 SELESAI")
print("=" * 60)