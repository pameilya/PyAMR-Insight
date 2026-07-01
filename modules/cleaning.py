# ==========================================================
# MODULE : DATA CLEANING
# PyAMR Surveillance System
# ==========================================================

import pandas as pd


def clean_data(df):
    """
    Membersihkan data kultur mikrobiologi.

    Parameter
    ---------
    df : pandas.DataFrame

    Return
    ------
    pandas.DataFrame
    """

    print("=" * 40)
    print("DATA CLEANING")
    print("=" * 40)

    # Salin dataframe agar data asli tidak berubah
    clean_df = df.copy()

    # ------------------------------------------------------
    # 1. Hapus baris yang seluruhnya kosong
    # ------------------------------------------------------
    clean_df = clean_df.dropna(how="all")

    # ------------------------------------------------------
    # 2. Hapus kolom yang seluruhnya kosong
    # ------------------------------------------------------
    clean_df = clean_df.dropna(axis=1, how="all")

    # ------------------------------------------------------
    # 3. Hapus spasi pada nama kolom
    # ------------------------------------------------------
    clean_df.columns = clean_df.columns.str.strip()

    # ------------------------------------------------------
    # 4. Hapus spasi pada data bertipe string
    # ------------------------------------------------------
    for col in clean_df.columns:

        if clean_df[col].dtype == "object":

            clean_df[col] = clean_df[col].astype(str).str.strip()

    # ------------------------------------------------------
    # 5. Hapus data duplikat
    # ------------------------------------------------------
    before = len(clean_df)

    clean_df = clean_df.drop_duplicates()

    after = len(clean_df)

    duplicate = before - after

    # ------------------------------------------------------
    # 6. Reset index
    # ------------------------------------------------------
    clean_df = clean_df.reset_index(drop=True)

    # ------------------------------------------------------
    # Ringkasan
    # ------------------------------------------------------
    print()

    print("Cleaning selesai")

    print(f"Jumlah data : {len(clean_df)}")

    print(f"Duplikasi dihapus : {duplicate}")

    print()

    return clean_df