# AI Revenue Reconciliation & Data Trust Agent

An AI-powered Business Analytics solution that automates cross-system revenue reconciliation between **Sales Orders** and **Finance Billing Ledgers**. Instead of spending hours running manual SQL checks and Excel VLOOKUPs, this project pairs **deterministic SQL validation** (`DuckDB` + `Pandas`) with **structured Generative AI synthesis** (`OpenAI` + `Pydantic`) to deliver audit-ready executive reports inside a `Streamlit` dashboard.

---

## Business Problem
When Sales reports higher bookings than Finance reports in recognized revenue, leadership loses trust in executive dashboards. Manually isolating duplicate orders, missing invoices, and unrecorded discounts slows down weekly reporting and increases decision risk.

## Architectural Principle
To keep financial reporting accurate and auditable, this project enforces a strict separation of responsibilities:
1. **Deterministic Computation (`DuckDB` / Python):** All SQL joins, variance calculations, duplicate detection, and governance status rules (`APPROVED`, `HOLD_FOR_REVIEW`, `ESCALATE`) run deterministically in Python/SQL.
2. **AI Agent Reasoning (`OpenAI` + `Pydantic`):** The LLM never performs math or overrides governance rules. It receives validated SQL findings and generates a structured executive summary, likely business causes, and prioritized action items.

---

## Architecture

![Reconciliation architecture](./reconciliation-architecture-diagram.png)

---

## Key Features
- **Automated Reconciliation Checks:** Detects duplicate orders, missing invoices, and billing amount mismatches using `DuckDB`.
- **Deterministic Governance Rules:** Enforces consistent `APPROVED`, `HOLD_FOR_REVIEW`, or `ESCALATE` thresholds in Python.
- **Structured AI Output:** Uses `Pydantic` schemas to guarantee reliable, machine-readable JSON reports.
- **Interactive Dashboard:** `Streamlit` UI featuring live re-run controls, KPI cards, status banners, discrepancy charts, and executive narratives.

---

## Project Structure
```text
ai-revenue-reconciliation-agent/
├── app.py                       # Streamlit dashboard UI
├── environment.yml              # Conda environment (conda-forge)
├── .env.example                 # Template for API keys
├── .gitignore                   # Ignore .env, cache, and local DB files
├── README.md
├── src/
│   ├── __init__.py
│   ├── schemas.py               # Pydantic models for structured LLM output
│   ├── db_manager.py            # DuckDB setup, SQL checks & governance rules
│   ├── agent.py                 # OpenAI agent orchestration
│   └── main.py                  # CLI entry point for running the pipeline
└── outputs/
    └── reports/                 # Generated reconciliation_report.json
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/ai-revenue-reconciliation-agent.git
cd ai-revenue-reconciliation-agent
```

### 2. Create & Activate the Conda Environment
```bash
conda env create -f environment.yml
conda activate env-rev-reconcile
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env` and add your OpenAI API key:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the Pipeline (CLI)
```bash
python -m src.main
```
This runs the DuckDB reconciliation checks, invokes the AI agent, and writes the structured report to `outputs/reports/reconciliation_report.json`.

### 5. Launch the Streamlit Dashboard
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser to view the executive summary, KPI metrics, and discrepancy breakdown.

## Streamlit Dashboard Output

The dashboard report is available as [AI-Revenue-Reconciliation-Data-Trust-Dashboard.pdf](./outputs/reports/AI-Revenue-Reconciliation-Data-Trust-Dashboard.pdf).

### Dashboard Preview

![AI Revenue Reconciliation and Data Trust Dashboard](./outputs/reports/dashboard-preview/page-1.png)

**Report Status:** ESCALATE - Material Discrepancy Detected

**KPI Summary**

| Sales Orders Total | Finance Billing Total | Net Variance | Variance % |
|---:|---:|---:|---:|
| $150,000.00 | $92,000.00 | $58,000.00 | 38.7% |

**Executive Summary**

The reconciliation identified a substantial variance of $58,000 between sales orders and billed amounts, representing a 38.67% discrepancy. Key issues include duplicate orders causing significant overstatement and missing invoices contributing to understated revenue. Immediate resolution is required to avoid fiscal discrepancies impacting financial reports.

**Recommended Actions**

1. Implement stricter validation checks to prevent order duplication in the sales system.
2. Reinforce alignment of order entry and billing cycles to ensure all sales are invoiced promptly.
3. Investigate and resolve amount mismatches with the finance department to ensure accurate billing.

**Discrepancy Breakdown**

| Category | Affected Records | Dollar Impact | Likely Business Cause |
|---|---:|---:|---|
| Duplicate Order | 1 | $40,000 | Data entry error or non-deduplication of sales orders |
| Missing Invoice | 1 | $15,000 | Incomplete revenue to billing cycle alignment |
| Amount Mismatch | 1 | $3,000 | Discounts, returns, or manual adjustments not reflected in both systems |

---

## Tech Stack
- **Data & SQL:** Python 3.11, DuckDB, Pandas, NumPy
- **AI & Validation:** OpenAI API (`gpt-4o`), Pydantic, python-dotenv
- **Visualization:** Streamlit