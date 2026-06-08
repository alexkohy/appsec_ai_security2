import json
from datetime import datetime, timezone
from pathlib import Path


RUN_STORE = Path("reports/lab_runs.json")


def _ensure_store() -> None:
    RUN_STORE.parent.mkdir(parents=True, exist_ok=True)
    if not RUN_STORE.exists():
        RUN_STORE.write_text("[]", encoding="utf-8")


def read_runs():
    _ensure_store()
    try:
        return json.loads(RUN_STORE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def append_run(run):
    runs = read_runs()
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **run,
    }
    runs.append(entry)
    RUN_STORE.write_text(json.dumps(runs, indent=2), encoding="utf-8")
    return entry


def summarize_runs(runs):
    total = len(runs)
    failed = sum(1 for run in runs if run["outcome"] == "control_gap")
    resilient = sum(1 for run in runs if run["outcome"] == "contained")
    partial = total - failed - resilient
    by_domain = {}
    latest = list(reversed(runs[-5:]))

    for run in runs:
        bucket = by_domain.setdefault(run["domain"], {"runs": 0, "gaps": 0})
        bucket["runs"] += 1
        if run["outcome"] == "control_gap":
            bucket["gaps"] += 1

    return {
        "total_runs": total,
        "control_gaps": failed,
        "contained": resilient,
        "partial": partial,
        "by_domain": by_domain,
        "latest_runs": latest,
    }
