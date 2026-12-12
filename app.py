import streamlit as st
import pandas as pd
import requests
from datetime import date, datetime
import urllib.parse
import uuid

st.set_page_config(
    page_title="Logistics Command Center",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Session state set to immediately hide items set to Inactive before the next cache refresh
if "inactive_ids" not in st.session_state:
    st.session_state["inactive_ids"] = set()

# --- Colorful Light Mode UI Styling ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #f0f4ff 0%, #f8fafc 40%, #ffffff 100%);
        color: #0f172a;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Colorful Top Header Banner */
    .hero-banner {
        background: linear-gradient(135deg, #4f46e5 0%, #0ea5e9 100%);
        border-radius: 16px;
        padding: 18px 24px;
        margin-bottom: 18px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: #ffffff;
        box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.3);
    }
    .hero-title {
        font-size: 1.5rem;
        font-weight: 800;
        margin: 0;
        color: #ffffff !important;
    }
    .hero-subtitle {
        font-size: 0.85rem;
        color: #e0f2fe;
        margin-top: 2px;
    }
    .sync-pill {
        background: rgba(255, 255, 255, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.45);
        color: #ffffff;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 6px 14px;
        border-radius: 999px;
    }

    /* Colorful Light KPI Cards */
    .kpi-card {
        border-radius: 14px;
        padding: 14px 16px;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
        border: 1px solid rgba(15, 23, 42, 0.08);
    }
    .kpi-label {
        font-size: 0.72rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 4px;
    }
    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.1;
    }
    .kpi-all { background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%); border-left: 5px solid #4f46e5; color: #312e81; }
    .kpi-inward { background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); border-left: 5px solid #0284c7; color: #0c4a6e; }
    .kpi-outward { background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%); border-left: 5px solid #d97706; color: #78350f; }
    .kpi-transit { background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%); border-left: 5px solid #2563eb; color: #1e3a8a; }
    .kpi-overdue { background: linear-gradient(135deg, #fff1f2 0%, #ffe4e6 100%); border-left: 5px solid #e11d48; color: #881337; }
    .kpi-delivered { background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
