"""
Robot Vacuum Cleaner Design Decision Support Dashboard
=======================================================
Bitirme Projesi — Streamlit Dashboard
ABSA + QFD + Consistency Analysis + Cost-Benefit Analysis

Çalıştırmak için:
    pip install streamlit pandas plotly openpyxl numpy
    streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============================================================
# SAYFA AYARLARI
# ============================================================
st.set_page_config(
    page_title="Robot Vacuum Design Decision Support",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS ile kart stili
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 5px;
    }
    .metric-value {
        font-size: 28px;
        font-weight: bold;
    }
    .metric-label {
        font-size: 14px;
        opacity: 0.9;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0 20px;
        background-color: #f0f2f6;
        border-radius: 8px 8px 0 0;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #4A90E2;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# VERİLER
# ============================================================

# Customer Requirements + Degree of Importance
CR_DATA = pd.DataFrame([
    {"CR": "Mop/Wet Cleaning Performance",     "DI": 0.1596, "Mentions": 742, "Avg Sentiment": 0.186},
    {"CR": "Sweeping/Dry Cleaning Performance","DI": 0.1350, "Mentions": 787, "Avg Sentiment": 0.574},
    {"CR": "Mapping & Navigation",             "DI": 0.1346, "Mentions": 485, "Avg Sentiment": 0.191},
    {"CR": "Carpet Performance",               "DI": 0.0968, "Mentions": 312, "Avg Sentiment": -0.074},
    {"CR": "Battery & Charging",               "DI": 0.0563, "Mentions": 198, "Avg Sentiment": -0.087},
    {"CR": "Obstacle Detection & Sensors",     "DI": 0.0553, "Mentions": 256, "Avg Sentiment": 0.003},
    {"CR": "Build & Material Quality",         "DI": 0.0502, "Mentions": 175, "Avg Sentiment": -0.085},
    {"CR": "Ease of Use",                      "DI": 0.0491, "Mentions": 234, "Avg Sentiment": 0.617},
    {"CR": "Setup & Initial Use",              "DI": 0.0458, "Mentions": 167, "Avg Sentiment": 0.327},
    {"CR": "App & Software",                   "DI": 0.0356, "Mentions": 156, "Avg Sentiment": 0.108},
    {"CR": "Sound/Noise Level",                "DI": 0.0256, "Mentions": 134, "Avg Sentiment": 0.086},
    {"CR": "Water Tank",                       "DI": 0.0253, "Mentions": 98,  "Avg Sentiment": -0.371},
    {"CR": "Brush & Filter",                   "DI": 0.0251, "Mentions": 112, "Avg Sentiment": -0.358},
])

# Design Requirements + Absolute Importance + Cost Scores (S1, S2)
DR_DATA = pd.DataFrame([
    {"DR": "DR1",  "Name": "Suction Power",              "Unit": "Pa",       "S1": "4000",       "S2": "8000",      "AI": 0.3236, "Cost_S1": 3, "Cost_S2": 5},
    {"DR": "DR2",  "Name": "Sound Pressure Level",       "Unit": "dB",       "S1": "68",         "S2": "55",        "AI": 0.1029, "Cost_S1": 2, "Cost_S2": 4},
    {"DR": "DR3",  "Name": "Mop Downward Pressure",      "Unit": "N",        "S1": "6",          "S2": "12",        "AI": 0.1967, "Cost_S1": 4, "Cost_S2": 9},
    {"DR": "DR4",  "Name": "Mop Pad Rotation Speed",     "Unit": "RPM",      "S1": "150",        "S2": "200",       "AI": 0.2067, "Cost_S1": 5, "Cost_S2": 8},
    {"DR": "DR5",  "Name": "Water Discharge Precision",  "Unit": "ml/min",   "S1": "±2.0",       "S2": "±0.5",      "AI": 0.1959, "Cost_S1": 3, "Cost_S2": 8},
    {"DR": "DR6",  "Name": "LiDAR Scanning Frequency",   "Unit": "Hz",       "S1": "5",          "S2": "10",        "AI": 0.2385, "Cost_S1": 3, "Cost_S2": 7},
    {"DR": "DR7",  "Name": "Angular Resolution",         "Unit": "°",        "S1": "1.0",        "S2": "0.5",       "AI": 0.1881, "Cost_S1": 4, "Cost_S2": 9},
    {"DR": "DR8",  "Name": "3D Obstacle Detection Error","Unit": "mm",       "S1": "10",         "S2": "2",         "AI": 0.1841, "Cost_S1": 4, "Cost_S2": 10},
    {"DR": "DR9",  "Name": "Chassis Climbing Capacity",  "Unit": "mm",       "S1": "15",         "S2": "20",        "AI": 0.1243, "Cost_S1": 2, "Cost_S2": 5},
    {"DR": "DR10", "Name": "Total Device Height",        "Unit": "mm",       "S1": "100",        "S2": "85",        "AI": 0.0227, "Cost_S1": 3, "Cost_S2": 8},
    {"DR": "DR11", "Name": "Battery Energy Density",     "Unit": "Wh/m²",    "S1": "0.35",       "S2": "0.25",      "AI": 0.2045, "Cost_S1": 4, "Cost_S2": 8},
    {"DR": "DR12", "Name": "Filtration Efficiency",      "Unit": "HEPA %",   "S1": "99.0 (E11)", "S2": "99.99 (H13)","AI": 0.1778, "Cost_S1": 3, "Cost_S2": 8},
    {"DR": "DR13", "Name": "App & Cloud Latency",        "Unit": "ms",       "S1": "500",        "S2": "100",       "AI": 0.1961, "Cost_S1": 3, "Cost_S2": 8},
    {"DR": "DR14", "Name": "Material Tensile Strength",  "Unit": "MPa",      "S1": "40",         "S2": "60",        "AI": 0.1159, "Cost_S1": 3, "Cost_S2": 7},
    {"DR": "DR15", "Name": "Mean Time Between Failures", "Unit": "h",        "S1": "1500",       "S2": "3000",      "AI": 0.2342, "Cost_S1": 4, "Cost_S2": 8},
])

# CR-DR Korelasyon Matrisi
CR_NAMES = CR_DATA["CR"].tolist()
DR_CODES = DR_DATA["DR"].tolist()

CR_DR_MATRIX = np.array([
    # DR1   DR2   DR3   DR4   DR5   DR6   DR7   DR8   DR9   DR10  DR11  DR12  DR13  DR14  DR15
    [0.3,  0.0,  1.0,  1.0,  0.9,  0.0,  0.0,  0.0,  0.0,  0.0,  0.2,  0.0,  0.0,  0.1,  0.2],  # Mop
    [1.0,  0.3,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.1,  0.4,  0.7,  0.0,  0.2,  0.5],  # Sweeping
    [0.0,  0.0,  0.0,  0.0,  0.0,  1.0,  1.0,  0.7,  0.0,  0.1,  0.0,  0.0,  0.5,  0.0,  0.2],  # Mapping
    [0.9,  0.1,  0.0,  0.0,  0.0,  0.3,  0.0,  0.0,  0.7,  0.0,  0.3,  0.5,  0.0,  0.0,  0.2],  # Carpet
    [0.5,  0.0,  0.0,  0.3,  0.3,  0.2,  0.4,  0.2,  0.2,  0.0,  1.0,  0.0,  0.0,  0.1,  0.2],  # Battery
    [0.0,  0.0,  0.0,  0.0,  0.0,  0.8,  0.7,  1.0,  0.3,  0.0,  0.1,  0.0,  0.3,  0.0,  0.2],  # Obstacle
    [0.0,  0.0,  0.1,  0.3,  0.3,  0.0,  0.0,  0.0,  0.2,  0.6,  0.0,  0.2,  0.0,  1.0,  0.7],  # Build
    [0.0,  0.4,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.2,  0.2,  0.0,  0.0,  0.7,  0.0,  0.2],  # Ease
    [0.0,  0.0,  0.0,  0.0,  0.1,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.8,  0.0,  0.0],  # Setup
    [0.0,  0.0,  0.0,  0.0,  0.0,  0.3,  0.1,  0.1,  0.0,  0.0,  0.0,  0.0,  1.0,  0.0,  0.1],  # App
    [0.6,  1.0,  0.2,  0.2,  0.1,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.3,  0.0],  # Sound
    [0.0,  0.0,  0.0,  0.0,  0.7,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.2,  0.2],  # Water Tank
    [0.4,  0.1,  0.0,  0.4,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  1.0,  0.0,  0.4,  0.5],  # Brush
])

# Roof Matrix (DR-DR korelasyon)
ROOF_MATRIX = np.array([
    [1.0,  0.9,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.3,  0.5,  0.7,  0.6,  0.0,  0.4,  0.5],
    [0.9,  1.0,  0.3,  0.8,  0.0,  0.2,  0.0,  0.0,  0.2,  0.0,  0.0,  0.3,  0.0,  0.5,  0.0],
    [0.0,  0.3,  1.0,  0.6,  0.5,  0.0,  0.0,  0.0,  0.5,  0.0,  0.7,  0.0,  0.0,  0.6,  0.4],
    [0.0,  0.8,  0.6,  1.0,  0.4,  0.0,  0.0,  0.0,  0.0,  0.0,  0.5,  0.0,  0.0,  0.4,  0.4],
    [0.0,  0.0,  0.5,  0.4,  1.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.2,  0.0,  0.4,  0.3,  0.4],
    [0.0,  0.2,  0.0,  0.0,  0.0,  1.0,  0.9,  0.8,  0.0,  0.6,  0.5,  0.0,  0.4,  0.2,  0.4],
    [0.0,  0.0,  0.0,  0.0,  0.0,  0.9,  1.0,  0.7,  0.0,  0.3,  0.4,  0.0,  0.4,  0.0,  0.3],
    [0.0,  0.0,  0.0,  0.0,  0.0,  0.8,  0.7,  1.0,  0.4,  0.4,  0.4,  0.0,  0.5,  0.0,  0.3],
    [0.3,  0.2,  0.5,  0.0,  0.0,  0.0,  0.0,  0.4,  1.0,  0.7,  0.3,  0.0,  0.0,  0.5,  0.5],
    [0.5,  0.0,  0.0,  0.0,  0.0,  0.6,  0.3,  0.4,  0.7,  1.0,  0.4,  0.0,  0.0,  0.4,  0.3],
    [0.7,  0.0,  0.7,  0.5,  0.2,  0.5,  0.4,  0.4,  0.3,  0.4,  1.0,  0.3,  0.0,  0.0,  0.6],
    [0.6,  0.3,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.3,  1.0,  0.0,  0.2,  0.4],
    [0.0,  0.0,  0.0,  0.0,  0.4,  0.4,  0.4,  0.5,  0.0,  0.0,  0.0,  0.0,  1.0,  0.0,  0.3],
    [0.4,  0.5,  0.6,  0.4,  0.3,  0.2,  0.0,  0.0,  0.5,  0.4,  0.0,  0.2,  0.0,  1.0,  0.6],
    [0.5,  0.0,  0.4,  0.4,  0.4,  0.4,  0.3,  0.3,  0.5,  0.3,  0.6,  0.4,  0.3,  0.6,  1.0],
])

# Top 50 kombinasyon
TOP50_DATA = [
    (1,  18391, 139.022, 92, "S2,S1,S1,S1,S2,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (2,  10199, 138.780, 92, "S1,S2,S1,S1,S2,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (3,  18327, 136.137, 89, "S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (4,  10135, 136.116, 89, "S1,S2,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (5,  17367, 135.034, 87, "S2,S1,S1,S1,S1,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (6,  18383, 134.914, 93, "S2,S1,S1,S1,S2,S2,S2,S2,S2,S1,S1,S2,S2,S2,S2"),
    (7,  2007,  134.757, 90, "S1,S1,S1,S1,S2,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (8,  9175,  134.494, 87, "S1,S2,S1,S1,S1,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (9,  18135, 133.530, 87, "S2,S1,S1,S1,S2,S2,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (10, 9943,  133.509, 87, "S1,S2,S1,S1,S2,S2,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (11, 10191, 133.383, 93, "S1,S2,S1,S1,S2,S2,S2,S2,S2,S1,S1,S2,S2,S2,S2"),
    (12, 10183, 133.276, 88, "S1,S2,S1,S1,S2,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2"),
    (13, 18263, 133.080, 86, "S2,S1,S1,S1,S2,S2,S2,S1,S2,S1,S2,S1,S2,S2,S2"),
    (14, 10133, 132.945, 85, "S1,S2,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S1,S2"),
    (15, 10071, 132.839, 86, "S1,S2,S1,S1,S2,S2,S2,S1,S2,S1,S2,S1,S2,S2,S2"),
    (16, 18325, 132.745, 85, "S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S1,S2"),
    (17, 9687,  132.694, 88, "S1,S2,S1,S1,S2,S1,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (18, 17303, 132.470, 84, "S2,S1,S1,S1,S1,S2,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (19, 17879, 132.373, 88, "S2,S1,S1,S1,S2,S1,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (20, 1943,  132.320, 87, "S1,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (21, 18375, 132.241, 88, "S2,S1,S1,S1,S2,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2"),
    (22, 9111,  132.150, 84, "S1,S2,S1,S1,S1,S2,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (23, 18319, 132.056, 90, "S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2,S2"),
    (24, 17359, 131.327, 88, "S2,S1,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S2,S2,S2"),
    (25, 9879,  131.158, 84, "S1,S2,S1,S1,S2,S2,S1,S2,S1,S1,S2,S1,S2,S2,S2"),
    (26, 18071, 130.958, 84, "S2,S1,S1,S1,S2,S2,S1,S2,S1,S1,S2,S1,S2,S2,S2"),
    (27, 10119, 130.941, 85, "S1,S2,S1,S1,S2,S2,S2,S2,S1,S1,S1,S1,S2,S2,S2"),
    (28, 983,   130.770, 85, "S1,S1,S1,S1,S1,S2,S2,S2,S2,S1,S2,S1,S2,S2,S2"),
    (29, 10127, 130.745, 90, "S1,S2,S1,S1,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2,S2"),
    (30, 18199, 130.504, 83, "S2,S1,S1,S1,S2,S2,S2,S1,S1,S1,S2,S1,S2,S2,S2"),
    (31, 10007, 130.483, 83, "S1,S2,S1,S1,S2,S2,S2,S1,S1,S1,S2,S1,S2,S2,S2"),
    (32, 9623,  130.392, 85, "S1,S2,S1,S1,S2,S1,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (33, 1999,  130.228, 91, "S1,S1,S1,S1,S2,S2,S2,S2,S2,S1,S1,S2,S2,S2,S2"),
    (34, 17111, 129.926, 82, "S2,S1,S1,S1,S1,S2,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (35, 17815, 129.851, 85, "S2,S1,S1,S1,S2,S1,S2,S2,S1,S1,S2,S1,S2,S2,S2"),
    (36, 8018,  129.834, 83, "S1,S1,S2,S2,S2,S2,S2,S1,S2,S1,S2,S1,S1,S2,S1"),
    (37, 18127, 129.815, 88, "S2,S1,S1,S1,S2,S2,S1,S2,S2,S1,S1,S2,S2,S2,S2"),
    (38, 1751,  129.777, 85, "S1,S1,S1,S1,S2,S2,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (39, 18255, 129.750, 87, "S2,S1,S1,S1,S2,S2,S2,S1,S2,S1,S1,S2,S2,S2,S2"),
    (40, 18311, 129.685, 85, "S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S1,S1,S2,S2,S2"),
    (41, 8919,  129.607, 82, "S1,S2,S1,S1,S1,S2,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (42, 1991,  129.560, 86, "S1,S1,S1,S1,S2,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2"),
    (43, 9431,  129.555, 83, "S1,S2,S1,S1,S2,S1,S1,S2,S2,S1,S2,S1,S2,S2,S2"),
    (44, 9167,  129.497, 88, "S1,S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S2,S2,S2"),
    (45, 18007, 129.449, 81, "S2,S1,S1,S1,S2,S2,S1,S1,S2,S1,S2,S1,S2,S2,S2"),
    (46, 9815,  129.429, 81, "S1,S2,S1,S1,S2,S2,S1,S1,S2,S1,S2,S1,S2,S2,S2"),
    (47, 9159,  129.390, 83, "S1,S2,S1,S1,S1,S2,S2,S2,S2,S1,S1,S1,S2,S2,S2"),
    (48, 17301, 129.389, 80, "S2,S1,S1,S1,S1,S2,S2,S2,S1,S1,S2,S1,S2,S1,S2"),
    (49, 1941,  129.368, 83, "S1,S1,S1,S1,S2,S2,S2,S2,S1,S1,S2,S1,S2,S1,S2"),
    (50, 9109,  129.290, 80, "S1,S2,S1,S1,S1,S2,S2,S2,S1,S1,S2,S1,S2,S1,S2"),
]

TOP50_DF = pd.DataFrame(TOP50_DATA, columns=["Rank", "Combo_Idx", "Add_Weighted", "Total_Cost", "DR_Levels"])
# DR sütunlarını ayır
for i in range(15):
    TOP50_DF[f"DR{i+1}"] = TOP50_DF["DR_Levels"].apply(lambda s: s.split(",")[i])

# Median değerler (Cost-Consistency Chart bölgesi için)
ADD_MEDIAN = TOP50_DF["Add_Weighted"].median()
COST_MEDIAN = TOP50_DF["Total_Cost"].median()


# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("# 🤖 Robot Vacuum")
    st.markdown("### Design Decision Support System")
    st.markdown("---")
    st.markdown("""
    **Methodology Pipeline:**
    1. Aspect-Based Sentiment Analysis
    2. Quality Function Deployment (QFD)
    3. Consistency Analysis (Tietje 2005)
    4. Cost-Benefit Analysis
    """)
    st.markdown("---")
    st.markdown("**Dataset:** 3792 Turkish customer reviews")
    st.markdown("**Sources:** Hepsiburada (1006), Trendyol (2786)")
    st.markdown("---")
    st.markdown("### References")
    st.caption("• Tietje, O. (2005). EJOR 162(2), 418-432.")
    st.caption("• Asan, U., Polat, S., Sanchez, R. (2008). IJTM 42(4), 459-487.")


# ============================================================
# ANA BAŞLIK
# ============================================================
st.markdown("# Robot Vacuum Cleaner Design Decision Support Dashboard")
st.markdown("##### Integrating ABSA, QFD, Consistency Analysis and Cost-Benefit Evaluation")
st.markdown("---")


# ============================================================
# TABS
# ============================================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 1. Sentiment & CR Analysis",
    "🏠 2. House of Quality",
    "🔍 3. Consistency Analysis",
    "💰 4. Cost-Benefit Analysis",
    "✅ 5. Final Decision"
])


# ============================================================
# TAB 1 — SENTIMENT & CR
# ============================================================
with tab1:
    st.header("Aspect-Based Sentiment Analysis Results")
    st.markdown("""
    Customer reviews were processed through Claude Sonnet 4 API for aspect extraction
    and sentiment scoring with recency-weighted averaging (λ=0.05).
    """)

    # Üst kart sıra — temel istatistikler
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Reviews", "3,792")
    with col2:
        st.metric("Customer Requirements", "13")
    with col3:
        st.metric("Aspects Extracted", "7,758")
    with col4:
        st.metric("LLM Processing Cost", "~$5")

    st.markdown("---")

    # CR tablosu
    col_a, col_b = st.columns([1, 1])
    with col_a:
        st.subheader("Degree of Importance (DI) by CR")
        fig = px.bar(
            CR_DATA.sort_values("DI", ascending=True),
            x="DI",
            y="CR",
            orientation='h',
            color="DI",
            color_continuous_scale="Blues",
            text="DI"
        )
        fig.update_traces(texttemplate='%{text:.4f}', textposition='outside')
        fig.update_layout(height=500, showlegend=False, yaxis_title="", xaxis_title="Degree of Importance")
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.subheader("Sentiment Distribution by CR")
        fig2 = px.bar(
            CR_DATA.sort_values("Avg Sentiment", ascending=True),
            x="Avg Sentiment",
            y="CR",
            orientation='h',
            color="Avg Sentiment",
            color_continuous_scale="RdYlGn",
            range_color=[-0.5, 0.7],
            text="Avg Sentiment"
        )
        fig2.update_traces(texttemplate='%{text:.3f}', textposition='outside')
        fig2.update_layout(height=500, showlegend=False, yaxis_title="", xaxis_title="Avg Sentiment Score")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    # CR Detay Tablosu
    st.subheader("CR Detail Table")
    st.dataframe(
        CR_DATA.style.background_gradient(subset=["DI"], cmap="Blues")
                     .background_gradient(subset=["Avg Sentiment"], cmap="RdYlGn"),
        use_container_width=True
    )

    # Örnek yorumlar placeholder
    with st.expander("📝 Sample Review Excerpts (ABSA Output)"):
        st.markdown("""
        > **CR: Mop/Wet Cleaning Performance** — *negative*
        > "Paspas kısmı tam olarak temizleyemiyor, lekeleri ovamadan geçiyor."

        > **CR: Mapping & Navigation** — *positive*
        > "Haritalama harika, evi adım adım çıkardı, bir yere çarpmıyor."

        > **CR: Sweeping/Dry Cleaning Performance** — *positive*
        > "Halıya imzasını atıyor cidden, tek seferde toplayamadığı yer kalmıyor."

        *(Note: Detailed ABSA outputs will be populated from the actual dataset.)*
        """)


# ============================================================
# TAB 2 — HOUSE OF QUALITY
# ============================================================
with tab2:
    st.header("Quality Function Deployment (QFD) — House of Quality")
    st.markdown("""
    Customer Requirements are translated into measurable Design Requirements through
    the House of Quality matrix. Absolute Importance values are computed via SUMPRODUCT
    of CR Degrees of Importance and CR-DR correlation strengths.
    """)

    # Üst metrik kartları
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Customer Requirements", "13")
    with col2:
        st.metric("Design Requirements", "15")
    with col3:
        st.metric("Top DR", f"DR1 — Suction ({DR_DATA.iloc[0]['AI']:.4f})")

    st.markdown("---")

    # House of Quality Heatmap
    st.subheader("CR–DR Relationship Matrix")
    fig_qfd = go.Figure(data=go.Heatmap(
        z=CR_DR_MATRIX,
        x=DR_CODES,
        y=CR_NAMES,
        colorscale="Blues",
        text=CR_DR_MATRIX,
        texttemplate="%{text:.1f}",
        textfont={"size": 11},
        hoverongaps=False,
        showscale=True,
        colorbar=dict(title="Correlation"),
    ))
    fig_qfd.update_layout(
        height=600,
        xaxis_title="Design Requirements (DR)",
        yaxis_title="Customer Requirements (CR)",
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig_qfd, use_container_width=True)

    st.markdown("---")

    # Absolute Importance bar chart
    col_a, col_b = st.columns([2, 1])
    with col_a:
        st.subheader("Absolute Importance by DR")
        dr_sorted = DR_DATA.sort_values("AI", ascending=True)
        fig_ai = px.bar(
            dr_sorted,
            x="AI", y="Name",
            orientation='h',
            color="AI",
            color_continuous_scale="Viridis",
            text="AI",
            hover_data=["DR", "S1", "S2"]
        )
        fig_ai.update_traces(texttemplate='%{text:.4f}', textposition='outside')
        fig_ai.update_layout(height=500, showlegend=False, yaxis_title="", xaxis_title="Absolute Importance")
        st.plotly_chart(fig_ai, use_container_width=True)

    with col_b:
        st.subheader("Top 5 DRs")
        top5_dr = DR_DATA.sort_values("AI", ascending=False).head(5)
        for _, row in top5_dr.iterrows():
            st.markdown(f"""
            **{row['DR']} — {row['Name']}**
            AI: `{row['AI']:.4f}`
            Levels: {row['S1']} {row['Unit']} → {row['S2']} {row['Unit']}
            ---
            """)

    st.markdown("---")

    # Roof Matrix
    st.subheader("Roof Matrix — DR-DR Inter-Correlations")
    st.markdown("Absolute relationship strength between DR pairs (no directional distinction).")

    # Mask upper triangle for visualization
    mask = np.triu(np.ones_like(ROOF_MATRIX, dtype=bool), k=1)
    roof_display = np.where(mask, np.nan, ROOF_MATRIX)

    fig_roof = go.Figure(data=go.Heatmap(
        z=roof_display,
        x=DR_CODES,
        y=DR_CODES,
        colorscale="Oranges",
        text=np.where(~np.isnan(roof_display), roof_display, ""),
        texttemplate="%{text:.1f}",
        textfont={"size": 10},
        hoverongaps=False,
        showscale=True,
        colorbar=dict(title="Correlation"),
    ))
    fig_roof.update_layout(
        height=600,
        yaxis=dict(autorange="reversed"),
    )
    st.plotly_chart(fig_roof, use_container_width=True)


# ============================================================
# TAB 3 — CONSISTENCY ANALYSIS
# ============================================================
with tab3:
    st.header("Consistency Analysis")
    st.markdown("""
    Following Tietje (2005) and Asan, Polat & Sanchez (2008) methodology, all $2^{15} = 32{,}768$
    possible design combinations were evaluated for technical consistency using a weighted
    additive scoring approach where AI values from QFD serve as weights.
    """)

    # Üst metrikler
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Total Combinations", "32,768")
    with col2:
        st.metric("CLEAN (Consistent)", "1,120", delta="-31,648", delta_color="off")
    with col3:
        st.metric("Filter Effectiveness", "96.6%")
    with col4:
        st.metric("Top Score (Add)", "139.022")
    with col5:
        st.metric("Pairwise Comparisons", "210")

    st.markdown("---")

    # Consistency score dağılımı
    col_a, col_b = st.columns([1, 1])
    with col_a:
        st.subheader("Consistency Matrix Score Distribution")
        score_dist = pd.DataFrame([
            {"Score": "1 (Totally Inconsistent)", "Count": 16, "Color": "#D32F2F"},
            {"Score": "2 (Partially Inconsistent)", "Count": 26, "Color": "#FFA726"},
            {"Score": "3 (Structurally Independent)", "Count": 244, "Color": "#FFF59D"},
            {"Score": "4 (Effectively Supporting)", "Count": 113, "Color": "#81C784"},
            {"Score": "5 (Strongly Supporting)", "Count": 21, "Color": "#2E7D32"},
        ])
        fig_dist = px.bar(score_dist, x="Score", y="Count", color="Color",
                          color_discrete_map={c: c for c in score_dist["Color"]},
                          text="Count")
        fig_dist.update_traces(textposition='outside', showlegend=False)
        fig_dist.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_dist, use_container_width=True)

    with col_b:
        st.subheader("RAW vs CLEAN Version")
        version_data = pd.DataFrame({
            "Version": ["RAW", "CLEAN"],
            "Combinations": [32768, 1120],
        })
        fig_v = px.bar(version_data, x="Version", y="Combinations", color="Version",
                       color_discrete_map={"RAW": "#9E9E9E", "CLEAN": "#4CAF50"},
                       text="Combinations")
        fig_v.update_traces(textposition='outside')
        fig_v.update_layout(height=400, showlegend=False, yaxis_type="log")
        st.plotly_chart(fig_v, use_container_width=True)

        st.info("""
        **CLEAN Version:** Combinations that contain at least one totally inconsistent (score=1)
        pair have been eliminated. Only 1,120 out of 32,768 combinations pass this filter,
        demonstrating the strong filtering power of consistency analysis.
        """)

    st.markdown("---")

    # Top 15 kombinasyon
    st.subheader("Top 15 Combinations (CLEAN-Top50-Add)")
    top15 = TOP50_DF.head(15).copy()
    display_cols = ["Rank", "Combo_Idx", "Add_Weighted", "Total_Cost"] + [f"DR{i+1}" for i in range(15)]
    top15_display = top15[display_cols]

    def color_levels(val):
        if val == "S1":
            return "background-color: #FFE0B2; color: #5D4037; font-weight: bold;"
        elif val == "S2":
            return "background-color: #C8E6C9; color: #1B5E20; font-weight: bold;"
        return ""

    dr_cols = [f"DR{i+1}" for i in range(15)]
    st.dataframe(
        top15_display.style.applymap(color_levels, subset=dr_cols)
                            .background_gradient(subset=["Add_Weighted"], cmap="Blues"),
        use_container_width=True,
        height=560
    )

    st.markdown("---")

    # En iyi kombinasyon kartı
    st.subheader("🏆 Best Combination (Rank #1)")
    best = TOP50_DF.iloc[0]
    col_a, col_b = st.columns([1, 2])

    with col_a:
        st.markdown(f"""
        **Combo Index:** `{best['Combo_Idx']}`
        **Weighted Additive Score:** `{best['Add_Weighted']:.3f}`
        **Total Cost:** `{best['Total_Cost']}`
        **Number of S2 (Premium):** `{sum(1 for i in range(15) if best[f'DR{i+1}']=='S2')}/15`
        """)

    with col_b:
        # Best kombinasyondaki seçimler
        best_levels = []
        for i, row in DR_DATA.iterrows():
            lvl = best[row['DR']]
            value = row['S2'] if lvl == 'S2' else row['S1']
            best_levels.append({
                "DR": row['DR'],
                "Name": row['Name'],
                "Level": lvl,
                "Value": f"{value} {row['Unit']}",
                "AI": row['AI']
            })
        best_df = pd.DataFrame(best_levels)
        st.dataframe(
            best_df.style.applymap(color_levels, subset=["Level"]),
            use_container_width=True,
            hide_index=True,
            height=560
        )


# ============================================================
# TAB 4 — COST-BENEFIT ANALYSIS
# ============================================================
with tab4:
    st.header("Cost-Benefit Analysis")
    st.markdown("""
    Each combination is evaluated through a cost score derived from sector benchmarking
    of leading manufacturers (Roborock, Dreame, Mova, Narwal). The Cost-Consistency Chart
    positions configurations in four strategic quadrants.
    """)

    # Üst metrikler
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Combinations Analyzed", "50")
    with col2:
        st.metric("Cost Range", f"{TOP50_DF['Total_Cost'].min()}–{TOP50_DF['Total_Cost'].max()}")
    with col3:
        st.metric("Benefit Median", f"{ADD_MEDIAN:.2f}")
    with col4:
        st.metric("Cost Median", f"{COST_MEDIAN:.0f}")

    st.markdown("---")

    # Cost-Consistency Chart
    st.subheader("Cost–Consistency Chart")

    # Renk ataması: Top 5, 6-15, 16-50
    def get_rank_color(r):
        if r <= 5: return "Top 5"
        elif r <= 15: return "Rank 6-15"
        else: return "Rank 16-50"

    TOP50_DF["Group"] = TOP50_DF["Rank"].apply(get_rank_color)

    fig_cb = px.scatter(
        TOP50_DF,
        x="Add_Weighted",
        y="Total_Cost",
        color="Group",
        size_max=20,
        size=[20 if r<=5 else 14 if r<=15 else 10 for r in TOP50_DF["Rank"]],
        color_discrete_map={
            "Top 5": "#D32F2F",
            "Rank 6-15": "#F57C00",
            "Rank 16-50": "#1976D2",
        },
        hover_data=["Rank", "Combo_Idx"],
        text="Rank",
    )
    fig_cb.update_traces(textposition='top center', textfont=dict(size=10))

    # Quadrant rectangles
    x_min = TOP50_DF["Add_Weighted"].min() - 0.5
    x_max = TOP50_DF["Add_Weighted"].max() + 0.5
    y_min = TOP50_DF["Total_Cost"].min() - 1
    y_max = TOP50_DF["Total_Cost"].max() + 1

    fig_cb.add_shape(type="rect", x0=ADD_MEDIAN, y0=y_min, x1=x_max, y1=COST_MEDIAN,
                     fillcolor="#C8E6C9", opacity=0.3, line_width=0, layer="below")
    fig_cb.add_shape(type="rect", x0=x_min, y0=COST_MEDIAN, x1=ADD_MEDIAN, y1=y_max,
                     fillcolor="#FFCDD2", opacity=0.3, line_width=0, layer="below")
    fig_cb.add_shape(type="rect", x0=ADD_MEDIAN, y0=COST_MEDIAN, x1=x_max, y1=y_max,
                     fillcolor="#FFE0B2", opacity=0.3, line_width=0, layer="below")
    fig_cb.add_shape(type="rect", x0=x_min, y0=y_min, x1=ADD_MEDIAN, y1=COST_MEDIAN,
                     fillcolor="#BBDEFB", opacity=0.3, line_width=0, layer="below")

    # Median lines
    fig_cb.add_hline(y=COST_MEDIAN, line_dash="dash", line_color="black", opacity=0.5)
    fig_cb.add_vline(x=ADD_MEDIAN, line_dash="dash", line_color="black", opacity=0.5)

    # Quadrant labels
    fig_cb.add_annotation(x=x_max-0.1, y=y_min+0.5, text="<b>BEST SEGMENT</b><br>High Benefit, Low Cost",
                          showarrow=False, font=dict(size=11, color="#1B5E20"),
                          bgcolor="white", bordercolor="#1B5E20", borderwidth=1, xanchor="right")
    fig_cb.add_annotation(x=x_min+0.1, y=y_max-0.5, text="<b>WORST SEGMENT</b><br>Low Benefit, High Cost",
                          showarrow=False, font=dict(size=11, color="#B71C1C"),
                          bgcolor="white", bordercolor="#B71C1C", borderwidth=1, xanchor="left")
    fig_cb.add_annotation(x=x_max-0.1, y=y_max-0.5, text="<b>PREMIUM BUT COSTLY</b><br>High Benefit, High Cost",
                          showarrow=False, font=dict(size=11, color="#E65100"),
                          bgcolor="white", bordercolor="#E65100", borderwidth=1, xanchor="right")
    fig_cb.add_annotation(x=x_min+0.1, y=y_min+0.5, text="<b>CHEAP BUT LOW VALUE</b><br>Low Benefit, Low Cost",
                          showarrow=False, font=dict(size=11, color="#0D47A1"),
                          bgcolor="white", bordercolor="#0D47A1", borderwidth=1, xanchor="left")

    fig_cb.update_layout(
        height=650,
        xaxis_title="Weighted Additive Consistency Score (Benefit)",
        yaxis_title="Total Cost Score",
        showlegend=True,
        legend=dict(title="Ranking", x=0.85, y=0.5)
    )
    st.plotly_chart(fig_cb, use_container_width=True)

    # Notable transitions
    with st.expander("📌 Notable Cost Transitions"):
        st.markdown("""
        - **Rank 5→6 (cost 87→93):** adding S2 HEPA filtration + S2 water precision
        - **Rank 10→11 (cost 87→93):** switching to S2 HEPA filter
        - **Rank 22→23 (cost 84→90):** adding S2 Battery efficiency
        - **Rank 28→29 (cost 85→90):** switching to S2 HEPA + S2 Battery
        - **Lowest cost (80) at ranks 48 and 50:** minimal premium parts retained
        """)

    st.markdown("---")

    # Segment dağılımı
    st.subheader("Segment Distribution of Top 50 Combinations")
    def get_segment(row):
        if row["Add_Weighted"] >= ADD_MEDIAN and row["Total_Cost"] < COST_MEDIAN:
            return "Best Segment"
        elif row["Add_Weighted"] >= ADD_MEDIAN and row["Total_Cost"] >= COST_MEDIAN:
            return "Premium but Costly"
        elif row["Add_Weighted"] < ADD_MEDIAN and row["Total_Cost"] >= COST_MEDIAN:
            return "Worst Segment"
        else:
            return "Cheap but Low Value"
    TOP50_DF["Segment"] = TOP50_DF.apply(get_segment, axis=1)

    seg_counts = TOP50_DF["Segment"].value_counts().reset_index()
    seg_counts.columns = ["Segment", "Count"]
    seg_color_map = {
        "Best Segment": "#4CAF50",
        "Premium but Costly": "#FF9800",
        "Worst Segment": "#F44336",
        "Cheap but Low Value": "#2196F3",
    }
    fig_seg = px.pie(seg_counts, values="Count", names="Segment", color="Segment",
                     color_discrete_map=seg_color_map, hole=0.4)
    fig_seg.update_traces(textposition='inside', textinfo='percent+label+value')
    fig_seg.update_layout(height=400)
    st.plotly_chart(fig_seg, use_container_width=True)


# ============================================================
# TAB 5 — FINAL DECISION
# ============================================================
with tab5:
    st.header("Final Design Decision Recommendation")
    st.markdown("""
    Based on the integrated analysis of customer voice (ABSA), engineering importance (QFD),
    technical feasibility (Consistency Analysis) and economic viability (Cost-Benefit Analysis),
    the following design configurations are recommended for product development.
    """)

    # Best Segment kombinasyonlarını bul
    best_seg = TOP50_DF[TOP50_DF["Segment"] == "Best Segment"].sort_values("Add_Weighted", ascending=False)
    if len(best_seg) == 0:
        # Eğer Best Segment'te kombinasyon yoksa, sınıra en yakın olanları al
        st.warning("No combinations strictly fall into the Best Segment quadrant. Showing top candidates near the boundary.")
        recommendations = TOP50_DF.head(3).copy()
    else:
        recommendations = best_seg.head(3).copy()
        # Eğer 3'ten az varsa diğerlerinden ekle
        if len(recommendations) < 3:
            others = TOP50_DF[~TOP50_DF["Rank"].isin(recommendations["Rank"])].head(3 - len(recommendations))
            recommendations = pd.concat([recommendations, others])

    # 3 kombinasyonu yan yana göster
    st.subheader("🏆 Top 3 Recommended Configurations")
    cols = st.columns(min(3, len(recommendations)))

    medals = ["🥇", "🥈", "🥉"]
    for i, (_, row) in enumerate(recommendations.iterrows()):
        if i >= 3: break
        with cols[i]:
            st.markdown(f"### {medals[i]} Rank #{row['Rank']}")
            st.metric("Benefit (Add)", f"{row['Add_Weighted']:.3f}")
            st.metric("Cost", f"{row['Total_Cost']}")
            st.metric("Benefit/Cost Ratio", f"{row['Add_Weighted']/row['Total_Cost']:.3f}")

            st.markdown(f"**Segment:** `{row['Segment']}`")

            with st.expander("🔧 DR Configuration"):
                for j in range(15):
                    dr_row = DR_DATA.iloc[j]
                    lvl = row[f'DR{j+1}']
                    value = dr_row['S2'] if lvl == 'S2' else dr_row['S1']
                    emoji = "🟢" if lvl == "S2" else "🟠"
                    st.markdown(f"{emoji} **{dr_row['DR']}** ({dr_row['Name']}): `{value} {dr_row['Unit']}` ({lvl})")

    st.markdown("---")

    # Karşılaştırma
    st.subheader("Configuration Comparison")
    compare_data = []
    for _, row in recommendations.iterrows():
        for j in range(15):
            dr_row = DR_DATA.iloc[j]
            lvl = row[f'DR{j+1}']
            value = dr_row['S2'] if lvl == 'S2' else dr_row['S1']
            compare_data.append({
                "DR": dr_row['DR'],
                "Description": dr_row['Name'],
                f"Rank #{row['Rank']}": f"{lvl} ({value} {dr_row['Unit']})"
            })

    # Pivot
    compare_df = pd.DataFrame(compare_data)
    compare_pivot = compare_df.pivot_table(
        index=["DR", "Description"],
        values=[c for c in compare_df.columns if c.startswith("Rank")],
        aggfunc="first"
    ).reset_index()

    st.dataframe(compare_pivot, use_container_width=True, hide_index=True)

    st.markdown("---")

    # Decision insight box
    st.subheader("📋 Decision Insight")

    top_rec = recommendations.iloc[0]
    s2_count = sum(1 for i in range(15) if top_rec[f'DR{i+1}']=='S2')

    st.success(f"""
    **Primary Recommendation:** Rank #{top_rec['Rank']} configuration delivers a weighted
    consistency benefit of **{top_rec['Add_Weighted']:.3f}** at a total cost score of
    **{top_rec['Total_Cost']}**, providing a benefit-to-cost ratio of
    **{top_rec['Add_Weighted']/top_rec['Total_Cost']:.3f}**.

    This configuration adopts the premium (S2) level for **{s2_count} out of 15** design requirements,
    balancing technical excellence with implementation feasibility.

    **Strategic Rationale:** This configuration falls into the **{top_rec['Segment']}** quadrant
    of the Cost-Consistency Chart, indicating that it is among the most balanced choices
    in terms of customer-driven value and engineering cost.
    """)

    st.info("""
    **Note:** The cost scores used in this analysis are based on sector benchmarking by the project team.
    For final implementation decisions, these scores should be validated through detailed engineering
    cost analysis and supplier quotations.
    """)


# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.caption("Robot Vacuum Cleaner Design Decision Support System | Bitirme Projesi | "
           "Methodology: ABSA + QFD + Consistency Analysis + Cost-Benefit Analysis")
