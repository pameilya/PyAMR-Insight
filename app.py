import os
import streamlit as st

# ===============================
# IMPORT MODULES
# ===============================

from modules.import_data import import_data
from modules.cleaning import clean_data
from modules.quality_control import quality_control
from modules.antibiogram import generate_antibiogram
from modules.resistance import resistance_analysis
from modules.visualization import create_visualizations
from modules.early_warning import early_warning
from modules.export import export_report

# ===============================
# PAGE CONFIG
# ===============================

st.set_page_config(
    page_title="PyAMR Insight",
    page_icon="🦠",
    layout="wide"
)

# ===============================
# SIDEBAR
# ===============================

with st.sidebar:

    st.title("🦠 PyAMR Insight")

    st.write("CR (Cegah Resistance)")

    logo_path = "assets/logo.png"

    if os.path.exists(logo_path):
        st.image(logo_path)

    st.markdown("---")

    st.write(
        """
PyAMR Insight membantu membuat:

- Antibiogram
- Resistance Analysis
- Early Warning
- Visualization
- Excel Report
"""
    )

# ===============================
# HEADER
# ===============================

st.title("🦠 PyAMR Insight")

st.caption(
    "Automated Antibiogram & AMR Surveillance Dashboard"
)

st.markdown("---")

# ===============================
# UPLOAD
# ===============================

uploaded_file = st.file_uploader(
    "Upload Raw Excel File",
    type=["xlsx"]
)

if uploaded_file is not None:

    st.success("File berhasil diupload.")

    if st.button(
        "🚀 PROCESS DATA",
        use_container_width=True
    ):

        progress = st.progress(0)

        status = st.empty()

        # ======================================
        # STEP 1
        # ======================================

        status.info("Importing Data...")

        progress.progress(10)

        df = import_data(uploaded_file)

        # ======================================
        # STEP 2
        # ======================================

        status.info("Cleaning Data...")

        progress.progress(20)

        df = clean_data(df)

        # ======================================
        # STEP 3
        # ======================================

        status.info("Quality Control...")

        progress.progress(35)

        df = quality_control(df)

        # ======================================
        # STEP 4
        # ======================================

        status.info("Generating Antibiogram...")

        progress.progress(50)

        antibiogram_df = generate_antibiogram(df)

        # ======================================
        # STEP 5
        # ======================================

        status.info("Resistance Analysis...")

        progress.progress(65)

        (
            top_resistant,
            top_sensitive,
            organism_summary
        ) = resistance_analysis(
            antibiogram_df
        )

        # ======================================
        # STEP 6
        # ======================================

        status.info("Creating Visualization...")

        progress.progress(80)

        (
            fig1,
            fig2,
            fig3
        ) = create_visualizations(
            top_resistant,
            top_sensitive,
            organism_summary
        )

        # ======================================
        # STEP 7
        # ======================================

        status.info("Early Warning...")

        progress.progress(90)

        warning_df = early_warning(
            top_resistant
        )

        # ======================================
        # STEP 8
        # ======================================

        status.info("Export Report...")

        progress.progress(100)

        report = export_report(
            antibiogram_df,
            top_resistant,
            top_sensitive,
            organism_summary,
            warning_df
        )

        status.success(
            "Analysis Completed Successfully"
        )
	# =====================================================
        # SUMMARY
        # =====================================================

        st.divider()

        st.subheader("📊 Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Culture Records",
                len(df)
            )

        with col2:
            st.metric(
                "Organisms",
                df["Organisme"].nunique()
            )

        with col3:
            st.metric(
                "Antibiotics",
                df["Antibiotik"].nunique()
            )

        st.divider()

        # =====================================================
        # TABS
        # =====================================================

        tab1, tab2, tab3, tab4, tab5 = st.tabs(
            [
                "🦠 Antibiogram",
                "📈 Resistance",
                "🚨 Early Warning",
                "📊 Visualization",
                "📥 Report"
            ]
        )

        # =====================================================
        # TAB 1
        # =====================================================

        with tab1:

            st.subheader("Antibiogram")

            st.dataframe(
                antibiogram_df,
                use_container_width=True
            )

        # =====================================================
        # TAB 2
        # =====================================================

        with tab2:

            st.subheader("Top Resistant Antibiotics")

            st.dataframe(
                top_resistant,
                use_container_width=True
            )

            st.subheader("Top Sensitive Antibiotics")

            st.dataframe(
                top_sensitive,
                use_container_width=True
            )

            st.subheader("Resistance by Organism")

            st.dataframe(
                organism_summary,
                use_container_width=True
            )

        # =====================================================
        # TAB 3
        # =====================================================

        with tab3:

            st.subheader("Early Warning")

            st.dataframe(
                warning_df,
                use_container_width=True
            )

        # =====================================================
        # TAB 4
        # =====================================================

        with tab4:

            st.subheader("Visualization")

            st.pyplot(fig1)

            st.pyplot(fig2)

            st.pyplot(fig3)

        # =====================================================
        # TAB 5
        # =====================================================

        with tab5:

            st.subheader("Download Report")

            with open(report, "rb") as file:

                 st.download_button(
                    label="📥 Download AMR Report",
                    data=file,
                    file_name="AMR_Report.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )

st.divider()

st.caption(
    "🦠 PyAMR Insight v1.0 | CR (Cegah Resistance)"
)