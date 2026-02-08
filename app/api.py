from fastapi import FastAPI
from app.schemas import Snapshot
from app.projection_engine import project_snapshot

app = FastAPI(title="Wealth Projection API")


@app.get("/")
def root():
    return {"message": "Wealth Projection API is running"}


@app.post("/projections")
def get_projections(snapshot: Snapshot, goal_target: float | None = None):
    """
    Accepts a Snapshot JSON and optional goal_target.
    Returns net worth projections and goal estimate.
    """
    result = project_snapshot(snapshot, goal_target)
    return result
