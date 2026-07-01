# ==========================================================
# MODULE : QUALITY CONTROL
# PyAMR Surveillance System
# ==========================================================

import pandas as pd


def quality_control(df):

    """
    Mengecek kualitas dataset sebelum dianalisis.
    """

    print("=" * 40)
    print("QUALITY CONTROL")
    print("=" * 40)

    required_columns = [

        "Patient ID",

        "Specimen ID",

        "Tanggal Kultur",

        "Jenis Spesimen",

        "Ruangan",

        "Umur",

        "Jenis Kelamin",

        "Organisme",

        "Antibiotik",

        "MIC",

        "Interpretasi",

        "ESBL",

        "MRSA",

        "Carbapenemase"

    ]

    # ==============================
    # CEK KOLOM
    # ==============================

    missing_columns = []

    for col in required_columns:

        if col not in df.columns:

            missing_columns.append(col)

    if len(missing_columns) == 0:

        print("✓ Semua kolom wajib tersedia")

    else:

        print("Kolom yang belum ada:")

        for col in missing_columns:

            print("-", col)

    # ==============================
    # CEK NILAI KOSONG
    # ==============================

    print()

    print("Jumlah Missing Value")

    print(df.isnull().sum())

    # ==============================
    # CEK INTERPRETASI
    # ==============================

    valid = ["S", "I", "R"]

    salah = df[
        ~df["Interpretasi"].isin(valid)
    ]

    print()

    print("Interpretasi tidak valid :", len(salah))

    # ==============================
    # CEK DUPLIKAT
    # ==============================

    duplicate = df.duplicated().sum()

    print()

    print("Data duplikat :", duplicate)

    print()

    print("QC selesai.")

    return df