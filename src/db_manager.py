import duckdb

def setup_sample_data(db_path: str = ":memory:") -> duckdb.DuckDBPyConnection:
    con = duckdb.connect(database=db_path)

    con.execute("""
        CREATE OR REPLACE TABLE orders (
            order_id VARCHAR,
            region VARCHAR,
            order_date DATE,
            order_amount DOUBLE,
            status VARCHAR
        );
        INSERT INTO orders VALUES
            ('ORD-101', 'East', '2026-12-18', 25000.0, 'Closed'),
            ('ORD-102', 'West', '2026-12-19', 40000.0, 'Closed'),
            ('ORD-102', 'West', '2026-12-19', 40000.0, 'Closed'), -- Duplicate entry
            ('ORD-103', 'East', '2026-12-20', 15000.0, 'Closed'), -- Missing in billing
            ('ORD-104', 'North', '2026-12-21', 30000.0, 'Closed'); -- Discount mismatch
    """)

    con.execute("""
        CREATE OR REPLACE TABLE billing_ledger (
            invoice_id VARCHAR,
            order_id VARCHAR,
            billed_amount DOUBLE,
            billed_date DATE
        );
        INSERT INTO billing_ledger VALUES
            ('INV-901', 'ORD-101', 25000.0, '2026-12-19'),
            ('INV-902', 'ORD-102', 40000.0, '2026-12-20'),
            ('INV-904', 'ORD-104', 27000.0, '2026-12-22'); -- 10% unrecorded discount
    """)
    return con


def run_reconciliation_checks(con: duckdb.DuckDBPyConnection) -> dict:
    orders_total = con.execute("SELECT SUM(order_amount) FROM orders").fetchone()[0]
    billing_total = con.execute("SELECT SUM(billed_amount) FROM billing_ledger").fetchone()[0]

    duplicates = con.execute("""
        SELECT order_id, COUNT(*) AS cnt, SUM(order_amount) - MIN(order_amount) AS inflated_amount
        FROM orders
        GROUP BY order_id
        HAVING COUNT(*) > 1
    """).df().to_dict(orient="records")

    missing_invoices = con.execute("""
        SELECT o.order_id, o.region, o.order_amount
        FROM orders o
        LEFT JOIN billing_ledger b ON o.order_id = b.order_id
        WHERE b.order_id IS NULL
    """).df().to_dict(orient="records")

    mismatches = con.execute("""
        WITH dedup_orders AS (
            SELECT DISTINCT order_id, order_amount FROM orders
        )
        SELECT o.order_id, o.order_amount, b.billed_amount, (o.order_amount - b.billed_amount) AS variance
        FROM dedup_orders o
        JOIN billing_ledger b ON o.order_id = b.order_id
        WHERE o.order_amount != b.billed_amount
    """).df().to_dict(orient="records")

    def determine_report_status(findings: dict) -> str:
        orders_total = findings["orders_total"] or 1.0
        variance_pct = abs(findings["net_variance"]) / orders_total

        if findings["net_variance"] == 0 and not findings["duplicate_orders"] and not findings["missing_invoices"]:
            return "APPROVED"
        elif variance_pct > 0.05 or abs(findings["net_variance"]) >= 5000 or len(findings["duplicate_orders"]) > 0:
            return "ESCALATE"
        else:
            return "HOLD_FOR_REVIEW"

    findings = {
        "orders_total": orders_total,
        "billing_total": billing_total,
        "net_variance": orders_total - billing_total,
        "duplicate_orders": duplicates,
        "missing_invoices": missing_invoices,
        "amount_mismatches": mismatches,
    }
    findings["report_status"] = determine_report_status(findings)
    return findings