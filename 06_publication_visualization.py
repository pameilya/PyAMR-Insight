# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 6 : PUBLICATION VISUALIZATION
# PART 1
# ==========================================================

import os
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# STYLE GRAFIK
# ==========================================================

plt.style.use("ggplot")

plt.rcParams["figure.figsize"] = (10,6)
plt.rcParams["figure.dpi"] = 300
plt.rcParams["font.size"] = 11

# ==========================================================
# FILE
# ==========================================================

INPUT_FILE = "output/Resistance_Analysis.xlsx"

FIGURE_FOLDER = "figures"

REPORT_FILE = "output/Visualization_Report.txt"

# ==========================================================
# CEK FILE
# ==========================================================

if not os.path.exists(INPUT_FILE):

    print("ERROR : Resistance_Analysis.xlsx tidak ditemukan")

    exit()

# ==========================================================
# MEMBUAT FOLDER FIGURE
# ==========================================================

if not os.path.exists(FIGURE_FOLDER):

    os.makedirs(FIGURE_FOLDER)

print("="*60)
print("STEP 6 : PUBLICATION VISUALIZATION")
print("="*60)

# ==========================================================
# MEMBACA SEMUA SHEET
# ==========================================================

print()

print("Membaca data...")

most_resistant = pd.read_excel(
    INPUT_FILE,
    sheet_name="Most Resistant"
)

most_sensitive = pd.read_excel(
    INPUT_FILE,
    sheet_name="Most Sensitive"
)

organism = pd.read_excel(
    INPUT_FILE,
    sheet_name="Organism Resistance"
)

heatmap = pd.read_excel(
    INPUT_FILE,
    sheet_name="Heatmap Data"
)

sir = pd.read_excel(
    INPUT_FILE,
    sheet_name="SIR Distribution"
)

print("Semua sheet berhasil dibaca.")

# ==========================================================
# FIGURE 1
# TOP RESISTANT ANTIBIOTICS
# ==========================================================

print()

print("Membuat Figure 1...")

top10 = most_resistant.head(10)

plt.figure()

plt.barh(
    top10["Antibiotik"],
    top10["% Resistant"],
    color="firebrick"
)

plt.xlabel("Resistance (%)")

plt.ylabel("Antibiotic")

plt.title("Top 10 Resistant Antibiotics")

plt.gca().invert_yaxis()

for i,v in enumerate(top10["% Resistant"]):

    plt.text(v+1,i,f"{v:.1f}%")

plt.tight_layout()

plt.savefig(

    os.path.join(
        FIGURE_FOLDER,
        "Figure1_Top_Resistant_Antibiotics.png"
    )

)

plt.close()

print("Figure 1 selesai.")

# ==========================================================
# FIGURE 2
# TOP SENSITIVE ANTIBIOTICS
# ==========================================================

print()

print("Membuat Figure 2...")

top10 = most_sensitive.head(10)

plt.figure()

plt.barh(

    top10["Antibiotik"],

    top10["% Sensitive"],

    color="forestgreen"

)

plt.xlabel("Sensitivity (%)")

plt.ylabel("Antibiotic")

plt.title("Top 10 Sensitive Antibiotics")

plt.gca().invert_yaxis()

for i,v in enumerate(top10["% Sensitive"]):

    plt.text(v+1,i,f"{v:.1f}%")

plt.tight_layout()

plt.savefig(

    os.path.join(

        FIGURE_FOLDER,

        "Figure2_Top_Sensitive_Antibiotics.png"

    )

)

plt.close()

print("Figure 2 selesai.")

# ==========================================================
# FIGURE 3
# HEATMAP OF ANTIBIOTIC RESISTANCE
# ==========================================================

print()
print("Membuat Figure 3...")

heatmap_matrix = heatmap.pivot(
    index="Organisme",
    columns="Antibiotik",
    values="% Resistant"
)

heatmap_matrix = heatmap_matrix.fillna(0)

plt.figure(figsize=(12,7))

im = plt.imshow(
    heatmap_matrix,
    cmap="YlOrRd",
    aspect="auto"
)

plt.colorbar(im, label="Resistance (%)")

plt.xticks(
    range(len(heatmap_matrix.columns)),
    heatmap_matrix.columns,
    rotation=90
)

plt.yticks(
    range(len(heatmap_matrix.index)),
    heatmap_matrix.index
)

# Menampilkan nilai pada setiap sel
for i in range(len(heatmap_matrix.index)):
    for j in range(len(heatmap_matrix.columns)):
        value = heatmap_matrix.iloc[i, j]
        plt.text(
            j,
            i,
            f"{value:.0f}",
            ha="center",
            va="center",
            fontsize=8,
            color="black"
        )

plt.title("Heatmap of Antibiotic Resistance")

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURE_FOLDER,
        "Figure3_Resistance_Heatmap.png"
    ),
    dpi=300
)

plt.close()

print("Figure 3 selesai.")

# ==========================================================
# FIGURE 4
# TOP RESISTANT ORGANISMS
# ==========================================================

print()
print("Membuat Figure 4...")

top_org = organism.sort_values(
    "% Resistant",
    ascending=False
)

plt.figure(figsize=(10,6))

plt.barh(
    top_org["Organisme"],
    top_org["% Resistant"],
    color="steelblue"
)

plt.gca().invert_yaxis()

plt.xlabel("Average Resistance (%)")

plt.ylabel("Organism")

plt.title("Top Resistant Organisms")

# Menampilkan nilai pada batang
for i, value in enumerate(top_org["% Resistant"]):

    plt.text(
        value + 1,
        i,
        f"{value:.1f}%",
        va="center"
    )

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURE_FOLDER,
        "Figure4_Top_Resistant_Organisms.png"
    ),
    dpi=300
)

plt.close()

print("Figure 4 selesai.")

# ==========================================================
# FIGURE 5
# SIR DISTRIBUTION
# ==========================================================

print()
print("Membuat Figure 5...")

sir_plot = sir.set_index("Antibiotik")

plt.figure(figsize=(12,6))

plt.bar(
    sir_plot.index,
    sir_plot["Sensitive (S)"],
    label="Sensitive",
    color="forestgreen"
)

plt.bar(
    sir_plot.index,
    sir_plot["Intermediate (I)"],
    bottom=sir_plot["Sensitive (S)"],
    label="Intermediate",
    color="gold"
)

plt.bar(
    sir_plot.index,
    sir_plot["Resistant (R)"],
    bottom=sir_plot["Sensitive (S)"] +
           sir_plot["Intermediate (I)"],
    label="Resistant",
    color="firebrick"
)

plt.xticks(rotation=90)

plt.ylabel("Number of Isolates")

plt.xlabel("Antibiotic")

plt.title("Distribution of Susceptible, Intermediate and Resistant Isolates")

plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURE_FOLDER,
        "Figure5_SIR_Distribution.png"
    ),
    dpi=300
)

plt.close()

print("Figure 5 selesai.")

# ==========================================================
# MEMBUAT VISUALIZATION REPORT
# ==========================================================

print()
print("Membuat Visualization Report...")

figure_list = [
    "Figure1_Top_Resistant_Antibiotics.png",
    "Figure2_Top_Sensitive_Antibiotics.png",
    "Figure3_Resistance_Heatmap.png",
    "Figure4_Top_Resistant_Organisms.png",
    "Figure5_SIR_Distribution.png"
]

jumlah_figure = 0

with open(REPORT_FILE, "w", encoding="utf-8") as report:

    report.write("=============================================\n")
    report.write("PUBLICATION VISUALIZATION REPORT\n")
    report.write("=============================================\n\n")

    report.write("Visualization Summary\n\n")

    for fig in figure_list:

        lokasi = os.path.join(FIGURE_FOLDER, fig)

        if os.path.exists(lokasi):

            report.write(f"[OK] {fig}\n")

            jumlah_figure += 1

        else:

            report.write(f"[FAILED] {fig}\n")

    report.write("\n")

    report.write(f"Total Figure : {jumlah_figure}\n")

    report.write(f"Folder Output : {FIGURE_FOLDER}\n")

    report.write("\n")

    report.write("Generated Automatically by Python\n")

print("Visualization_Report.txt berhasil dibuat.")

# ==========================================================
# RINGKASAN
# ==========================================================

print()
print("="*60)
print("VISUALIZATION SUMMARY")
print("="*60)

print(f"Total Figure Dibuat : {jumlah_figure}")

print()

for fig in figure_list:

    print("✓", fig)

print()

print("Semua gambar disimpan pada folder :")

print(FIGURE_FOLDER)

print()

print("Visualization Report :")

print(REPORT_FILE)

print()

print("="*60)
print("STEP 6 SELESAI")
print("="*60)