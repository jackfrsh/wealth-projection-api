from typing import Optional
from app.schemas import Snapshot, FinancialItem, ProjectionResult, YearlyProjection, GoalProjection


def annualise_contribution(item: FinancialItem) -> float:
    """Convert contribution to annual value."""
    if not item.contribution:
        return 0.0
    if item.contribution.frequency == "monthly":
        return item.contribution.amount * 12
    return item.contribution.amount


def project_item(item: FinancialItem, years: int) -> float:
    """Project a single financial item over N years."""
    balance = item.balance
    contribution = annualise_contribution(item)

    for _ in range(years):
        balance *= (1 + item.annual_growth_rate)
        if item.kind == "asset":
            balance += contribution
        elif item.kind == "liability":
            balance -= contribution
            if balance < 0:
                balance = 0
    return round(balance, 2)


def net_worth_at_year(items: list[FinancialItem], year: int) -> float:
    total_assets = 0.0
    total_liabilities = 0.0
    for item in items:
        projected = project_item(item, year)
        if item.kind == "asset":
            total_assets += projected
        else:
            total_liabilities += projected
    return round(total_assets - total_liabilities, 2)


def estimate_goal_year(items: list[FinancialItem], target: float, max_years=100) -> Optional[int]:
    """Return year when net worth reaches target."""
    for year in range(1, max_years + 1):
        if net_worth_at_year(items, year) >= target:
            return year
    return None


def project_snapshot(snapshot: Snapshot, goal_target: float | None = None) -> ProjectionResult:
    """Calculate net worth projections and goal."""
    net_now = net_worth_at_year(snapshot.items, 0)
    projections = [
        YearlyProjection(year=year, net_worth=net_worth_at_year(snapshot.items, year))
        for year in snapshot.assumptions.projection_years
    ]
    goal = None
    if goal_target is not None:
        goal = GoalProjection(
            target=goal_target,
            estimated_years=estimate_goal_year(snapshot.items, goal_target)
        )
    return ProjectionResult(
        net_worth_now=net_now,
        projections=projections,
        goal=goal
    )
