from datetime import date
from typing import List, Optional
from pydantic import BaseModel


class Contribution(BaseModel):
    amount: float
    frequency: str  # 'monthly' or 'annual'


class FinancialItem(BaseModel):
    id: str
    name: str
    kind: str  # 'asset' or 'liability'
    category: str
    balance: float
    annual_growth_rate: float
    contribution: Optional[Contribution] = None


class ProjectionAssumptions(BaseModel):
    projection_years: List[int]
    contribution_timing: str = "end_of_year"


class Snapshot(BaseModel):
    currency: str
    as_of: date
    items: List[FinancialItem]
    assumptions: ProjectionAssumptions


class YearlyProjection(BaseModel):
    year: int
    net_worth: float


class GoalProjection(BaseModel):
    target: float
    estimated_years: Optional[int] = None


class ProjectionResult(BaseModel):
    net_worth_now: float
    projections: List[YearlyProjection]
    goal: Optional[GoalProjection] = None
