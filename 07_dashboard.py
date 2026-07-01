# ==========================================================
# AUTOMATED ANTIBIOGRAM & AMR SURVEILLANCE DASHBOARD
# STEP 7 : INTERACTIVE DASHBOARD
# ==========================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================================
# KONFIGURASI HALAMAN
# ==========================================================

st.set_page_config(
    page_title="AMR Surveillance Dashboard",
    layout="wide"
)

st.title("🦠 Automated Antibiogram & AMR Surveillance Dashboard")

st.markdown("---")

# ==========================================================
# FILE
# ==========================================================

INPUT_FILE = "output/Resistance_Analysis.xlsx"

if not os.path.exists(INPUT_FILE):

    st.error("Resistance_Analysis.xlsx tidak ditemukan")

    st.stop()

# ==========================================================
# MEMBACA DATA
# ==========================================================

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

# ==========================================================
# KPI
# ==========================================================

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Organisms",
    organism.shape[0]
)

col2.metric(
    "Total Antibiotics",
    most_resistant.shape[0]
)

col3.metric(
    "Total Records",
    heatmap.shape[0]
)

st.markdown("---")

# ==========================================================
# TOP RESISTANT
# ==========================================================

st.subheader("Top Resistant Antibiotics")

fig, ax = plt.subplots(figsize=(8,5))

top10 = most_resistant.head(10)

ax.barh(
    top10["Antibiotik"],
    top10["% Resistant"],
    color="firebrick"
)

ax.invert_yaxis()

ax.set_xlabel("Resistance (%)")

st.pyplot(fig)

# ==========================================================
# TOP SENSITIVE
# ==========================================================

st.subheader("Top Sensitive Antibiotics")

fig, ax = plt.subplots(figsize=(8,5))

top10 = most_sensitive.head(10)

ax.barh(
    top10["Antibiotik"],
    top10["% Sensitive"],
    color="forestgreen"
)

ax.invert_yaxis()

ax.set_xlabel("Sensitivity (%)")

st.pyplot(fig)

# ==========================================================
# TOP ORGANISM
# ==========================================================

st.subheader("Top Resistant Organisms")

fig, ax = plt.subplots(figsize=(8,5))

ax.barh(
    organism["Organisme"],
    organism["% Resistant"],
    color="steelblue"
)

ax.invert_yaxis()

ax.set_xlabel("Resistance (%)")

st.pyplot(fig)

# ==========================================================
# HEATMAP
# ==========================================================

st.subheader("Resistance Heatmap")

heatmap_matrix = heatmap.pivot(
    index="Organisme",
    columns="Antibiotik",
    values="% Resistant"
)

heatmap_matrix = heatmap_matrix.fillna(0)

fig, ax = plt.subplots(figsize=(12,6))

im = ax.imshow(
    heatmap_matrix,
    cmap="YlOrRd",
    aspect="auto"
)

ax.set_xticks(range(len(heatmap_matrix.columns)))
ax.set_xticklabels(
    heatmap_matrix.columns,
    rotation=90
)

ax.set_yticks(range(len(heatmap_matrix.index)))
ax.set_yticklabels(
    heatmap_matrix.index
)

plt.colorbar(im)

st.pyplot(fig)

# ==========================================================
# DATA
# ==========================================================

st.markdown("---")

st.subheader("Resistance Analysis Table")

st.dataframe(most_resistant)

st.success("Dashboard berhasil dimuat.")