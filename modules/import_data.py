# ==========================================================
# MODULE : IMPORT DATA
# PyAMR Surveillance System
# ==========================================================

import pandas as pd


def import_data(uploaded_file):

    try:

        # Membaca Excel
        df = pd.read_excel(uploaded_file)

        # Menghapus baris kosong
        df = df.dropna(how="all")

        # Menghapus kolom kosong
        df = df.dropna(axis=1, how="all")

        # Merapikan nama kolom
        df.columns = df.columns.str.strip()

        # Reset index
        df = df.reset_index(drop=True)

        print("="*40)
        print("IMPORT DATA")
        print("="*40)

        print(f"Jumlah baris : {len(df)}")
        print(f"Jumlah kolom : {len(df.columns)}")

        print("\n5 Data Pertama")

        print(df.head())

        return df

    except Exception as e:

        print("ERROR :", e)

        return None