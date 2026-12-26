from pydantic import BaseModel, Field

class DiscrepancySummary(BaseModel):
    category: str = Field(
        description="e.g., Duplicate Order, Missing Invoice, Amount Mismatch"
    )
    affected_records: int
    dollar_impact: float
    likely_business_cause: str

class ReconciliationReport(BaseModel):
    report_status: str = Field(
        description="APPROVED, HOLD_FOR_REVIEW, or ESCALATE"
    )
    orders_total: float
    billing_total: float
    net_variance: float
    discrepancies: list[DiscrepancySummary]
    executive_summary: str = Field(
        description="2-3 sentences explaining the variance to a non-technical CFO or VP."
    )
    recommended_actions: list[str]