# ==========================================================
# MODULE : EARLY WARNING SYSTEM
# PyAMR Surveillance System
# ==========================================================

import pandas as pd

# ==========================================================
# THRESHOLD
# ==========================================================

LOW_THRESHOLD = 20
HIGH_THRESHOLD = 50
CRITICAL_THRESHOLD = 70


def early_warning(top_resistant):
    """
    Menentukan tingkat risiko resistensi antibiotik.
    """

    print("=" * 50)
    print("STEP 7 : EARLY WARNING")
    print("=" * 50)

    warning_df = top_resistant.copy()

    risk = []
    recommendation = []
    priority = []

    for value in warning_df["% Resistant"]:

        if value >= CRITICAL_THRESHOLD:

            risk.append("Critical")
            priority.append(1)

            recommendation.append(
                "Stop empirical use. Immediate PPRA review."
            )

        elif value >= HIGH_THRESHOLD:

            risk.append("High")
            priority.append(2)

            recommendation.append(
                "Review empirical therapy."
            )

        elif value >= LOW_THRESHOLD:

            risk.append("Moderate")
            priority.append(3)

            recommendation.append(
                "Routine surveillance."
            )

        else:

            risk.append("Low")
            priority.append(4)

            recommendation.append(
                "Maintain monitoring."
            )

    warning_df["Risk Level"] = risk

    warning_df["Priority"] = priority

    warning_df["Recommendation"] = recommendation

    warning_df = warning_df.sort_values(
        "Priority"
    )

    print()

    print("Early Warning berhasil dibuat.")

    print()

    return warning_df