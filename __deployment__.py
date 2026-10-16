"""GitHub ingest workspace -- loads issues and pull requests from dlt-hub/dlt."""

from dlt.hub import run

from jaffle_shop.bad_incremental import load_jaffle_bad_incremental
from jaffle_shop.correct import load_jaffle_correct


__all__ = ["load_jaffle_correct", "load_jaffle_bad_incremental", "inspector"]


inspector = run.agent(
    "dlthub-platform:job-inspector",
    trigger=load_jaffle_bad_incremental.fail,
    require={"profile": "access"},
)
