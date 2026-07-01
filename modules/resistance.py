# ==========================================================
# MODULE : RESISTANCE ANALYSIS
# PyAMR Surveillance System
# ==========================================================

import pandas as pd


def resistance_analysis(antibiogram_df):
    """
    Menganalisis hasil antibiogram.

    Parameter
    ---------
    antibiogram_df : pandas.DataFrame

    Return
    ------
    top_resistant
    top_sensitive
    organism_summary
    """

    print("=" * 50)
    print("STEP 5 : RESISTANCE ANALYSIS")
    print("=" * 50)

    # ===========================================
    # TOP RESISTANT ANTIBIOTICS
    # ===========================================

    top_resistant = (
        antibiogram_df
        .sort_values("% Resistant", ascending=False)
        .reset_index(drop=True)
    )

    # ===========================================
    # TOP SENSITIVE ANTIBIOTICS
    # ===========================================

    top_sensitive = (
        antibiogram_df
        .sort_values("% Sensitive", ascending=False)
        .reset_index(drop=True)
    )

    # ===========================================
    # RESISTANCE BY ORGANISM
    # ===========================================

    organism_summary = (
        antibiogram_df
        .groupby("Organisme")["% Resistant"]
        .mean()
        .round(2)
        .reset_index()
    )

    organism_summary = organism_summary.rename(
        columns={
            "% Resistant": "Average Resistance (%)"
        }
    )

    organism_summary = organism_summary.sort_values(
        "Average Resistance (%)",
        ascending=False
    )

    print()

    print("Resistance analysis selesai.")

    print()

    return (
        top_resistant,
        top_sensitive,
        organism_summary
    )