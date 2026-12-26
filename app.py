import json
from pathlib import Path
import pandas as pd
import streamlit as st
from src.db_manager import setup_sample_data, run_reconciliation_checks
from src.agent import generate_ai_reconciliation_report

st.set_page_config(page_title="AI Revenue Reconciliation", layout="wide")
st.title("AI Revenue Reconciliation & Data Trust Dashboard")

REPORT_PATH = Path("outputs/reports/reconciliation_report.json")

# Sidebar action to re-run live
with st.sidebar:
    st.header("Controls")
    if st.button("Re-run Reconciliation Agent", type="primary"):
        with st.spinner("Running DuckDB checks & AI synthesis..."):
            conn = setup_sample_data()
            findings = run_reconciliation_checks(conn)
            report = generate_ai_reconciliation_report(findings)
            REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
            REPORT_PATH.write_text(report.model_dump_json(indent=2), encoding="utf-8")
        st.success("Report refreshed!")

# Load latest report
if not REPORT_PATH.exists():
    st.warning("No report found yet. Click 'Re-run Reconciliation Agent' in the sidebar.")
    st.stop()

data = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

# Status Banner
status = data["report_status"]
if status == "APPROVED":
    st.success(f"Report Status: **{status}** — Ready for Executive Distribution")
elif status == "HOLD_FOR_REVIEW":
    st.warning(f"Report Status: **{status}** — Review Variances Before Publishing")
else:
    st.error(f"Report Status: **{status}** — Material Discrepancy Detected")

# KPI Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Sales Orders Total", f"${data['orders_total']:,.2f}")
col2.metric("Finance Billing Total", f"${data['billing_total']:,.2f}")
col3.metric("Net Variance", f"${data['net_variance']:,.2f}")
variance_pct = (data["net_variance"] / data["orders_total"] * 100) if data["orders_total"] else 0
col4.metric("Variance %", f"{variance_pct:.1f}%")

st.divider()

# Executive Summary & Action Plan
left, right = st.columns([1.2, 1])
with left:
    st.subheader("Executive Summary")
    st.write(data["executive_summary"])
with right:
    st.subheader("Recommended Actions")
    for idx, action in enumerate(data["recommended_actions"], start=1):
        st.markdown(f"{idx}. {action}")

st.divider()

# Discrepancy Breakdown Table & Chart
st.subheader("Discrepancy Breakdown")
df = pd.DataFrame(data["discrepancies"])
if not df.empty:
    c1, c2 = st.columns([1.4, 1])
    with c1:
        st.dataframe(df, use_container_width=True, hide_index=True)
    with c2:
        st.bar_chart(df.set_index("category")["dollar_impact"])
else:
    st.info("No discrepancies detected.")