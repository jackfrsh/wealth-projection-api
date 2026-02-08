from datetime import date
from app.schemas import Snapshot, FinancialItem, Contribution, ProjectionAssumptions
from app.projection_engine import project_snapshot

def run_test():
    savings = FinancialItem(
        id="1",
        name="Savings Account",
        kind="asset",
        category="cash",
        balance=10000,
        annual_growth_rate=0.02,
        contribution=Contribution(
            amount=500,
            frequency="monthly"
        )
    )

    credit_card = FinancialItem(
        id="2",
        name="Credit Card",
        kind="liability",
        category="credit",
        balance=3000,
        annual_growth_rate=0.20,
        contribution=Contribution(
            amount=200,
            frequency="monthly"
        )
    )

    assumptions = ProjectionAssumptions(
        projection_years=[1, 5, 10, 20]
    )

    snapshot = Snapshot(
        currency="GBP",
        as_of=date.today(),
        items=[savings, credit_card],
        assumptions=assumptions
    )

    # Run projection
    result = project_snapshot(snapshot, goal_target=50000)

    print(result.model_dump_json(indent=2))

if __name__ == "__main__":
    run_test()
