from pathlib import Path
from src.db_manager import setup_sample_data, run_reconciliation_checks
from src.agent import generate_ai_reconciliation_report

def main():
    print("1. Setting up DuckDB tables and running deterministic SQL checks...")
    conn = setup_sample_data()
    findings = run_reconciliation_checks(conn)
    print(findings)
    print(f"   Net Variance Detected: ${findings['net_variance']:,.2f}")

    print("2. Invoking AI Reconciliation Agent...")
    report = generate_ai_reconciliation_report(findings)

    output_dir = Path("outputs/reports")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "reconciliation_report.json"
    output_file.write_text(report.model_dump_json(indent=2), encoding="utf-8")

    print(f"3. Done! Status: {report.report_status}")
    print(f"   Executive Summary:\n   {report.executive_summary}")
    print(f"   Saved full JSON report to: {output_file}")

if __name__ == "__main__":
    main()