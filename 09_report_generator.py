# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 9 : AUTOMATED REPORT GENERATOR
# ==========================================================

import pandas as pd
import os
from datetime import datetime

# ==========================================================
# FILE
# ==========================================================

ANTIBIOGRAM_FILE = "output/Antibiogram.xlsx"

RESISTANCE_FILE = "output/Resistance_Analysis.xlsx"

WARNING_FILE = "output/Warning_Report.xlsx"

OUTPUT_FILE = "output/AMR_Report.xlsx"

# ==========================================================
# CHECK FILE
# ==========================================================

for file in [ANTIBIOGRAM_FILE,
             RESISTANCE_FILE,
             WARNING_FILE]:

    if not os.path.exists(file):

        print(f"ERROR : {file} tidak ditemukan")

        exit()

print("="*60)
print("STEP 9 : AUTOMATED REPORT GENERATOR")
print("="*60)

# ==========================================================
# READ DATA
# ==========================================================

antibiogram = pd.read_excel(ANTIBIOGRAM_FILE)

most_resistant = pd.read_excel(
    RESISTANCE_FILE,
    sheet_name="Most Resistant"
)

warning = pd.read_excel(WARNING_FILE)

# ==========================================================
# SUMMARY
# ==========================================================

summary = pd.DataFrame({

    "Parameter":[

        "Generated",

        "Total Organisms",

        "Total Antibiotics",

        "Critical Risk",

        "High Risk",

        "Moderate Risk",

        "Low Risk"

    ],

    "Value":[

        datetime.now().strftime("%d-%m-%Y %H:%M"),

        antibiogram["Organisme"].nunique(),

        antibiogram["Antibiotik"].nunique(),

        len(warning[warning["Risk Level"]=="Critical"]),

        len(warning[warning["Risk Level"]=="High"]),

        len(warning[warning["Risk Level"]=="Moderate"]),

        len(warning[warning["Risk Level"]=="Low"])

    ]

})

# ==========================================================
# RECOMMENDATION
# ==========================================================

recommendation = warning[

    warning["Risk Level"].isin(

        ["Critical","High"]

    )

]

# ==========================================================
# EXPORT EXCEL
# ==========================================================

with pd.ExcelWriter(

    OUTPUT_FILE,

    engine="openpyxl"

) as writer:

    summary.to_excel(

        writer,

        sheet_name="Summary",

        index=False

    )

    antibiogram.to_excel(

        writer,

        sheet_name="Antibiogram",

        index=False

    )

    most_resistant.to_excel(

        writer,

        sheet_name="Resistance Analysis",

        index=False

    )

    warning.to_excel(

        writer,

        sheet_name="Early Warning",

        index=False

    )

    recommendation.to_excel(

        writer,

        sheet_name="Recommendations",

        index=False

    )

# ==========================================================
# OUTPUT
# ==========================================================

print()

print("AMR_Report.xlsx berhasil dibuat")

print()

print("="*60)

print("STEP 9 SELESAI")

print("="*60)