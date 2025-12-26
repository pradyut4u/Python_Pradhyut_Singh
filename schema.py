from typing import TypedDict, Optional, Union
from decimal import Decimal

class AgentState(TypedDict):
    value: Decimal
    percentage: Decimal
    operand_b: Decimal
    operation: str
    current_year: int
    total_years: int
    agent: str
    status: str
    audit_passed: bool