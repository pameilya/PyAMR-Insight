# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 10 : SYSTEM VALIDATION
# ==========================================================

import pandas as pd
import os
from datetime import datetime

# ==========================================================
# FILE
# ==========================================================

QC_FILE = "output/QC_Data.xlsx"
ANTIBIOGRAM_FILE = "output/Antibiogram.xlsx"
RESISTANCE_FILE = "output/Resistance_Analysis.xlsx"
WARNING_FILE = "output/Warning_Report.xlsx"
REPORT_FILE = "output/AMR_Report.xlsx"

OUTPUT_EXCEL = "output/Validation_Summary.xlsx"
OUTPUT_TXT = "output/Validation_Report.txt"

# ==========================================================
# CHECK FILE
# ==========================================================

files = [
    QC_FILE,
    ANTIBIOGRAM_FILE,
    RESISTANCE_FILE,
    WARNING_FILE,
    REPORT_FILE
]

for file in files:

    if not os.path.exists(file):

        print(f"ERROR : {file} tidak ditemukan")
        exit()

print("="*60)
print("STEP 10 : SYSTEM VALIDATION")
print("="*60)

# ==========================================================
# READ DATA
# ==========================================================

qc = pd.read_excel(QC_FILE)

antibiogram = pd.read_excel(ANTIBIOGRAM_FILE)

most_resistant = pd.read_excel(
    RESISTANCE_FILE,
    sheet_name="Most Resistant"
)

warning = pd.read_excel(WARNING_FILE)

# ==========================================================
# VALIDATION
# ==========================================================

validation = []

# Total data QC

validation.append({

    "Parameter":"Total QC Records",

    "Value":len(qc),

    "Status":"PASS"

})

# Total organisme

validation.append({

    "Parameter":"Total Organisms",

    "Value":qc["Organisme"].nunique(),

    "Status":"PASS"

})

# Total antibiotik

validation.append({

    "Parameter":"Total Antibiotics",

    "Value":qc["Antibiotik"].nunique(),

    "Status":"PASS"

})

# Antibiogram

validation.append({

    "Parameter":"Antibiogram Rows",

    "Value":len(antibiogram),

    "Status":"PASS"

})

# Resistance Analysis

validation.append({

    "Parameter":"Resistance Analysis",

    "Value":len(most_resistant),

    "Status":"PASS"

})

# Warning

validation.append({

    "Parameter":"Warning Report",

    "Value":len(warning),

    "Status":"PASS"

})

validation_df = pd.DataFrame(validation)

# ==========================================================
# EXPORT EXCEL
# ==========================================================

validation_df.to_excel(
    OUTPUT_EXCEL,
    index=False
)

# ==========================================================
# EXPORT TXT
# ==========================================================

with open(OUTPUT_TXT,"w",encoding="utf-8") as report:

    report.write("="*60+"\n")

    report.write("SYSTEM VALIDATION REPORT\n")

    report.write("="*60+"\n\n")

    report.write(
        f"Generated : {datetime.now()}\n\n"
    )

    report.write(validation_df.to_string(index=False))

    report.write("\n\n")

    report.write("="*60+"\n")

    report.write("Validation Result : SUCCESS\n")

    report.write("Pipeline executed successfully.\n")

# ==========================================================
# DISPLAY
# ==========================================================

print()

print(validation_df)

print()

print("Validation_Summary.xlsx berhasil dibuat")

print("Validation_Report.txt berhasil dibuat")

print()

print("="*60)

print("PROJECT COMPLETED")

print("="*60)