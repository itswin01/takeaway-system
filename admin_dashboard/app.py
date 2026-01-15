import streamlit as st
from api import (
    get_today_sales,
    get_weekly_sales,
    get_monthly_sales,
    get_summary,
    get_dummy_trend
)

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="Aurora Grand — Admin Console",
    layout="wide"
)

# ----------------------------
# Load CSS
# ----------------------------
with open("styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown("<div class='dashboard-title'>Aurora Grand — Admin Console</div>", unsafe_allow_html=True)
st.markdown("<div class='dashboard-subtitle'>Sales Overview</div>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# ----------------------------
# Admin Token (temporary)
# ----------------------------
ADMIN_TOKEN = st.text_input(
    "Admin JWT Token",
    type="password",
    help="Paste admin access token"
)

if not ADMIN_TOKEN:
    st.stop()

# ----------------------------
# Selector
# ----------------------------
view = st.selectbox(
    "Select sales view",
    ["Today", "Weekly", "Monthly"]
)

# ----------------------------
# Fetch Data
# ----------------------------
summary = get_summary(ADMIN_TOKEN)

if view == "Today":
    sales_data = get_today_sales(ADMIN_TOKEN)
    revenue = sales_data["revenue"]
elif view == "Weekly":
    sales_data = get_weekly_sales(ADMIN_TOKEN)
    revenue = sales_data["revenue"]
else:
    sales_data = get_monthly_sales(ADMIN_TOKEN)
    revenue = sales_data["revenue"]

# ----------------------------
# KPI Section
# ----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Revenue</div>
            <div class="kpi-value">₹ {revenue}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Orders</div>
            <div class="kpi-value">{summary["total_orders"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">View Mode</div>
            <div class="kpi-value">{view}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.markdown("<br>", unsafe_allow_html=True)
st.subheader("Revenue Trend")

trend = get_dummy_trend(view)

st.line_chart(
    trend,
    height=300
)
