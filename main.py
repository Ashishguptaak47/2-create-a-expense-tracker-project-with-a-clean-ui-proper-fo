import streamlit as st
import datetime
from tracker import ExpenseTracker, DEFAULT_CATEGORIES
import plotly.express as px
import pandas as pd

# Configure page styling
st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Expense Tracker
if "tracker" not in st.session_state:
    st.session_state.tracker = ExpenseTracker()

tracker = st.session_state.tracker
df = tracker.load_data()

# Custom CSS styling for modern UI
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar - Budgeting & Input
st.sidebar.title("💰 Tracker Controls")

# Set Monthly Budget
if "budget" not in st.session_state:
    st.session_state.budget = 1500.0

budget_input = st.sidebar.number_input("Set Monthly Budget ($)", min_value=1.0, value=float(st.session_state.budget), step=50.0)
st.session_state.budget = budget_input

# Add Expense Form
st.sidebar.markdown("---")
st.sidebar.subheader("📌 Add New Expense")
with st.sidebar.form("expense_form", clear_on_submit=True):
    date = st.date_input("Date", datetime.date.today())
    category = st.selectbox("Category", DEFAULT_CATEGORIES)
    amount = st.number_input("Amount ($)", min_value=0.01, step=1.0, format="%.2f")
    description = st.text_input("Description", placeholder="e.g., Grocery store purchase")
    
    submit_btn = st.form_submit_button("Add Expense")
    if submit_btn:
        if amount > 0:
            tracker.add_expense(date, category, amount, description)
            st.sidebar.success(f"Added ${amount:.2f} to {category}!")
            st.rerun()
        else:
            st.sidebar.error("Amount must be greater than 0.")

# Actions inside Sidebar
st.sidebar.markdown("---")
if st.sidebar.button("🗑️ Clear All Data", use_container_width=True):
    tracker.clear_all()
    st.success("All data cleared successfully!")
    st.rerun()

# Main Panel Layout
st.title("📈 Clean Personal Expense Tracker")
st.write("Keep track of your spending habits and manage your monthly budget easily.")

# Summary Metrics
total_spent = df["Amount"].sum() if not df.empty else 0.0
remaining_budget = st.session_state.budget - total_spent
budget_pct = min(1.0, max(0.0, total_spent / st.session_state.budget)) if st.session_state.budget > 0 else 1.0

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Spent", value=f"${total_spent:,.2f}", delta=f"Budget: ${st.session_state.budget:,.2f}", delta_color="off")
with col2:
    status_color = "normal" if remaining_budget >= 0 else "inverse"
    st.metric(label="Remaining Budget", value=f"${remaining_budget:,.2f}", delta=f"{((1 - budget_pct) * 100):.1f}% remaining", delta_color=status_color)
with col3:
    st.metric(label="Total Transactions", value=len(df))

# Budget Progress Bar
st.write("**Budget Usage Progress Bar**")
if budget_pct >= 1.0:
    st.progress(1.0)
    st.error("⚠️ Warning: You have exceeded your budget!")
elif budget_pct > 0.85:
    st.progress(budget_pct)
    st.warning("⚠️ Attention: You are close to exceeding your budget.")
else:
    st.progress(budget_pct)

st.markdown("---")

# Graphs section
if not df.empty:
    graph_col1, graph_col2 = st.columns([1, 1])
    
    with graph_col1:
        st.subheader("🍕 Spending by Category")
        category_sums = df.groupby("Category")["Amount"].sum().reset_index()
        fig_pie = px.pie(
            category_sums, 
            values='Amount', 
            names='Category', 
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_pie.update_layout(margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with graph_col2:
        st.subheader("📅 Daily Expense Trend")
        # Sort values by Date for consistent visualization
        df_sorted = df.sort_values("Date")
        daily_sums = df_sorted.groupby("Date")["Amount"].sum().reset_index()
        fig_line = px.line(
            daily_sums,
            x='Date',
            y='Amount',
            markers=True,
            labels={"Amount": "Total Spent ($)"},
            color_discrete_sequence=["#00CC96"]
        )
        fig_line.update_layout(margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig_line, use_container_width=True)

    # Details and Search
    st.subheader("📋 Transaction Details")
    search_query = st.text_input("🔎 Filter transactions by keyword (Description/Category)")
    
    # Filtering Logic
    filtered_df = df.copy()
    if search_query:
        filtered_df = filtered_df[
            filtered_df['Description'].str.contains(search_query, case=False, na=False) |
            filtered_df['Category'].str.contains(search_query, case=False, na=False)
        ]
    
    # Display table of values
    st.dataframe(
        filtered_df.sort_values(by="Date", ascending=False),
        column_config={
            "Date": st.column_config.DateColumn("Date", format="YYYY-MM-DD"),
            "Amount": st.column_config.NumberColumn("Amount", format="$%0.2f"),
            "Category": "Category",
            "Description": "Description"
        },
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No expenses logged yet! Use the sidebar input form to add your first expense record.")
