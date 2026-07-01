# ==========================================================
# MODULE : EXPORT REPORT
# PyAMR Surveillance System
# ==========================================================

import os
import pandas as pd


def export_report(
    antibiogram_df,
    top_resistant,
    top_sensitive,
    organism_summary,
    warning_df,
    output_folder="output"
):
    """
    Menyimpan seluruh hasil analisis
    ke dalam satu file Excel.
    """

    print("=" * 50)
    print("STEP 8 : EXPORT REPORT")
    print("=" * 50)

    os.makedirs(output_folder, exist_ok=True)

    output_file = os.path.join(
        output_folder,
        "AMR_Report.xlsx"
    )

    with pd.ExcelWriter(
        output_file,
        engine="openpyxl"
    ) as writer:

        antibiogram_df.to_excel(
            writer,
            sheet_name="Antibiogram",
            index=False
        )

        top_resistant.to_excel(
            writer,
            sheet_name="Top Resistant",
            index=False
        )

        top_sensitive.to_excel(
            writer,
            sheet_name="Top Sensitive",
            index=False
        )

        organism_summary.to_excel(
            writer,
            sheet_name="Organism Summary",
            index=False
        )

        warning_df.to_excel(
            writer,
            sheet_name="Early Warning",
            index=False
        )

    print()

    print("Report berhasil dibuat.")

    print(output_file)

    print()

    return output_file