# ==========================================================
# MODULE : VISUALIZATION
# PyAMR Surveillance System
# ==========================================================

import matplotlib.pyplot as plt


def create_visualizations(
    top_resistant,
    top_sensitive,
    organism_summary
):
    """
    Membuat grafik untuk dashboard.
    Return:
        fig1, fig2, fig3
    """

    print("=" * 50)
    print("STEP 6 : VISUALIZATION")
    print("=" * 50)

    # ======================================================
    # Figure 1
    # Top Resistant Antibiotics
    # ======================================================

    fig1, ax1 = plt.subplots(figsize=(8,5))

    top10 = top_resistant.head(10)

    ax1.barh(
        top10["Antibiotik"],
        top10["% Resistant"]
    )

    ax1.set_title("Top Resistant Antibiotics")

    ax1.set_xlabel("Resistance (%)")

    ax1.invert_yaxis()

    # ======================================================
    # Figure 2
    # Top Sensitive Antibiotics
    # ======================================================

    fig2, ax2 = plt.subplots(figsize=(8,5))

    top10 = top_sensitive.head(10)

    ax2.barh(
        top10["Antibiotik"],
        top10["% Sensitive"]
    )

    ax2.set_title("Top Sensitive Antibiotics")

    ax2.set_xlabel("Sensitive (%)")

    ax2.invert_yaxis()

    # ======================================================
    # Figure 3
    # Average Resistance by Organism
    # ======================================================

    fig3, ax3 = plt.subplots(figsize=(8,5))

    ax3.barh(
        organism_summary["Organisme"],
        organism_summary["Average Resistance (%)"]
    )

    ax3.set_title("Average Resistance by Organism")

    ax3.set_xlabel("Resistance (%)")

    ax3.invert_yaxis()

    print()

    print("Visualization berhasil dibuat.")

    print()

    return fig1, fig2, fig3

def save_figures(fig1, fig2, fig3):

    fig1.savefig(
        "figures/Figure1_Top_Resistant.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig2.savefig(
        "figures/Figure2_Top_Sensitive.png",
        dpi=300,
        bbox_inches="tight"
    )

    fig3.savefig(
        "figures/Figure3_Organism.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("Semua gambar berhasil disimpan.")