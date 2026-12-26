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

```mermaid
flowchart LR
    subgraph Data ["1. Data Layer (DuckDB)"]
        O[(Sales Orders)]
        B[(Billing Ledger)]
    end

    subgraph Det ["2. Deterministic Layer (Python + SQL)"]
        SQL["SQL Reconciliation Checks<br/>(Totals, Dupes, Missing, Mismatches)"]
        GOV["Governance Rule Engine<br/>(determine_report_status)"]
    end

    subgraph AI ["3. AI Agent Layer (OpenAI + Pydantic)"]
        LLM["GPT-4o Synthesis<br/>(Causes, Summary, Actions)"]
        VAL["Pydantic Schema<br/>(ReconciliationReport)"]
    end

    subgraph Out ["4. Delivery Layer"]
        JSON[("reconciliation_report.json")]
        UI["Streamlit Dashboard<br/>(app.py)"]
    end

    O --> SQL
    B --> SQL
    SQL --> GOV
    GOV -- "Verified Findings +<br/>Locked Status" --> LLM
    LLM --> VAL
    VAL --> JSON
    JSON --> UI
```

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

---

## Tech Stack
- **Data & SQL:** Python 3.11, DuckDB, Pandas, NumPy
- **AI & Validation:** OpenAI API (`gpt-4o`), Pydantic, python-dotenv
- **Visualization:** Streamlit