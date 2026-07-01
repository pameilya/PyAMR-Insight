# ==========================================================
# PIPELINE TEST
# PyAMR Surveillance System
# ==========================================================

# Import modules
from modules.import_data import import_data
from modules.cleaning import clean_data
from modules.quality_control import quality_control
from modules.antibiogram import generate_antibiogram
from modules.resistance import resistance_analysis
from modules.visualization import create_visualizations
from modules.early_warning import early_warning
from modules.export import export_report

# ==========================================================
# FILE INPUT
# ==========================================================

INPUT_FILE = "Dummy_AMR_Data_Expanded_50.xlsx"

# ==========================================================
# STEP 1 : IMPORT DATA
# ==========================================================

print("\nSTEP 1 : IMPORT DATA")

df = import_data(INPUT_FILE)

# ==========================================================
# STEP 2 : DATA CLEANING
# ==========================================================

print("\nSTEP 2 : DATA CLEANING")

df = clean_data(df)

# ==========================================================
# STEP 3 : QUALITY CONTROL
# ==========================================================

print("\nSTEP 3 : QUALITY CONTROL")

df = quality_control(df)

# ==========================================================
# FINISH
# ==========================================================

print("\n========================================")
print("PIPELINE BERHASIL DIJALANKAN")
print("========================================")

print("\nPreview Data:")

print(df.head())

print("\nSTEP 4 : ANTIBIOGRAM")

antibiogram_df = generate_antibiogram(df)

print()

print(antibiogram_df.head())

# ==========================================================
# STEP 5
# ==========================================================

print("\nSTEP 5 : RESISTANCE ANALYSIS")

top_resistant, top_sensitive, organism_summary = resistance_analysis(
    antibiogram_df
)

print("\nTOP 5 RESISTANT ANTIBIOTICS")

print(
    top_resistant[
        [
            "Organisme",
            "Antibiotik",
            "% Resistant"
        ]
    ].head()
)

print("\nTOP 5 SENSITIVE ANTIBIOTICS")

print(
    top_sensitive[
        [
            "Organisme",
            "Antibiotik",
            "% Sensitive"
        ]
    ].head()
)

print("\nRESISTANCE BY ORGANISM")

print(organism_summary)

# ==========================================================
# STEP 6
# ==========================================================

print("\nSTEP 6 : VISUALIZATION")

fig1, fig2, fig3 = create_visualizations(
    top_resistant,
    top_sensitive,
    organism_summary
)

# Menampilkan grafik saat pengembangan
import matplotlib.pyplot as plt

plt.show()

# ======================================================
# STEP 7
# ======================================================

print("\nSTEP 7 : EARLY WARNING")

warning_df = early_warning(top_resistant)

print()

print(
    warning_df[
        [
            "Antibiotik",
            "% Resistant",
            "Risk Level",
            "Recommendation"
        ]
    ].head(10)
)

# ======================================================
# STEP 8
# ======================================================

print("\nSTEP 8 : EXPORT REPORT")

report_file = export_report(
    antibiogram_df,
    top_resistant,
    top_sensitive,
    organism_summary,
    warning_df
)

print()

print("Lokasi Report")

print(report_file)