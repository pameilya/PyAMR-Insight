# ==========================================================
# MODULE : ANTIBIOGRAM ANALYSIS
# PyAMR Surveillance System
# ==========================================================

import pandas as pd


def generate_antibiogram(df):
    """
    Membuat antibiogram berdasarkan kombinasi
    Organisme dan Antibiotik.

    Parameter
    ---------
    df : pandas.DataFrame

    Return
    ------
    pandas.DataFrame
    """

    print("=" * 50)
    print("STEP 4 : ANTIBIOGRAM")
    print("=" * 50)

    # --------------------------------------------------
    # Hitung jumlah S, I, R
    # --------------------------------------------------

    antibiogram = (
        df.groupby(["Organisme", "Antibiotik", "Interpretasi"])
          .size()
          .unstack(fill_value=0)
    )

    # Pastikan kolom selalu ada
    for col in ["S", "I", "R"]:
        if col not in antibiogram.columns:
            antibiogram[col] = 0

    antibiogram = antibiogram[["S", "I", "R"]]

    # --------------------------------------------------
    # Hitung Total Isolat
    # --------------------------------------------------

    antibiogram["Total"] = (
        antibiogram["S"] +
        antibiogram["I"] +
        antibiogram["R"]
    )

    # --------------------------------------------------
    # Persentase Resistant
    # --------------------------------------------------

    antibiogram["% Resistant"] = (
        antibiogram["R"] /
        antibiogram["Total"] * 100
    ).round(2)

    antibiogram["% Sensitive"] = (
        antibiogram["S"] /
        antibiogram["Total"] * 100
    ).round(2)

    antibiogram["% Intermediate"] = (
        antibiogram["I"] /
        antibiogram["Total"] * 100
    ).round(2)

    antibiogram = antibiogram.reset_index()

    print()

    print("Antibiogram berhasil dibuat.")

    print(f"Jumlah kombinasi : {len(antibiogram)}")

    print()

    return antibiogram