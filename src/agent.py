import os
from dotenv import load_dotenv
from openai import OpenAI
from src.schemas import ReconciliationReport

load_dotenv()

def generate_ai_reconciliation_report(findings: dict) -> ReconciliationReport:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

    client = OpenAI(api_key=api_key)

    prompt = f"""
    You are a Senior Business Analytics Reconciliation Agent.
    Review the following deterministic SQL reconciliation output between Sales Orders and Finance Billing:

    {findings}

    Analyze the discrepancies, assess the business impact, and decide whether the weekly executive
    dashboard should be APPROVED, HOLD_FOR_REVIEW, or ESCALATE.
    Use these strict governance thresholds to set report_status:
    - APPROVED: net_variance_pct == 0% and no duplicate orders or missing invoices.
    - HOLD_FOR_REVIEW: net_variance_pct > 0% and <= 5%, OR total variance < $5,000.
    - ESCALATE: net_variance_pct > 5%, OR total variance >= $5,000, OR any duplicate order exists.
    """

    response = client.beta.chat.completions.parse(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "You produce accurate, executive-ready data trust and reconciliation reports."
            },
            {"role": "user", "content": prompt},
        ],
        response_format=ReconciliationReport,
    )
    report = response.choices[0].message.parsed
    report.report_status = findings["report_status"]  # Guarantee Python governance wins
    return report