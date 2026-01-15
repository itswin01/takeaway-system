import streamlit as st
from datetime import datetime, date

from api import (
    get_today_sales,
    get_weekly_sales,
    get_monthly_sales,
    get_summary,
    get_dummy_trend,
    get_all_orders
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

st.sidebar.title("Admin Panel")

page = st.sidebar.radio(
    "Navigate",
    ["Sales Overview", "Orders"]
)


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

if page == "Sales Overview":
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

elif page == "Orders":

    st.markdown("<div class='dashboard-title'>Order Management</div>", unsafe_allow_html=True)
    st.markdown("<div class='dashboard-subtitle'>Operational Overview</div>", unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    view = st.selectbox(
        "View",
        ["Today's Orders", "Past Orders"]
    )

    # 👇 THIS IS THE LINE YOU WERE ASKING ABOUT
    orders = get_all_orders(ADMIN_TOKEN)


    from datetime import datetime, date
    today = date.today()

    filtered_orders = []
    for o in orders:
        order_date = datetime.fromisoformat(o["created_at"]).date()

        if view == "Today's Orders" and order_date == today:
            filtered_orders.append(o)
        elif view == "Past Orders" and order_date < today:
            filtered_orders.append(o)

    pending, preparing, completed = [], [], []

    for order in filtered_orders:
        if order["status"] == "pending":
            pending.append(order)
        elif order["status"] == "preparing":
            preparing.append(order)
        else:
            completed.append(order)

    col1, col2, col3 = st.columns(3)

    def render_orders(title, orders):
        st.markdown(f"### {title}")
        if not orders:
            st.caption("No orders")
        for o in orders:
            time = datetime.fromisoformat(o["created_at"]).strftime("%d %b %Y · %H:%M")
            st.markdown(
                f"""
                <div class="kpi-card" style="margin-bottom:12px;">
                    <div class="kpi-label">Order #{o['id']}</div>
                    <div class="kpi-value">₹ {o['total_amount']}</div>
                    <div class="kpi-label">{o['status'].capitalize()}</div>
                    <div class="kpi-label">{time}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    with col1:
        render_orders("Pending", pending)

    with col2:
        render_orders("Preparing", preparing)

    with col3:
        render_orders("Completed", completed)
