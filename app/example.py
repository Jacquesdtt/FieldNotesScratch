from datetime import timedelta

from sqlalchemy import select

from .domain import today
from .models import Entry, Investigation, Project


def get_or_create_example(db):
    record = db.scalar(select(Investigation).where(Investigation.example.is_(True)).limit(1))
    if record:
        return record

    day = today()
    project = Project(
        name="Retail transaction pipeline",
        purpose="Worked example using a fictional pipeline that publishes daily retail transactions.",
        constraints="The source replays a delivery after a transient failure. Consumers expect one row per transaction key.",
        responsibilities="Investigate rerun behaviour and document the evidence for a change.",
        architecture="Vendor feed → staging → published transactions",
        status="Active",
        start_date=day - timedelta(days=4),
        example=True,
    )
    db.add(project)
    db.flush()
    record = Investigation(
        title="Duplicate records after a pipeline rerun",
        problem="An unchanged input batch creates duplicate target records on its second run.",
        project_id=project.id,
        guidance="Guided",
        status="Open",
        example=True,
        understanding="In the example fixture, source identifiers are unique. The publish step appends the same rows on every run.",
        questions="How should conflicting source updates for the same key be resolved?",
        next_step="Test keyed merge with a late-arriving record and a forced failure before commit.",
    )
    db.add(record)
    db.flush()
    records = [
        (
            "Hypothesis",
            "understand",
            "Understand",
            3,
            "I suspect the feed contains duplicate transaction identifiers.",
            "",
        ),
        (
            "Observation",
            "understand",
            "Understand",
            2,
            "The example feed contains 12 rows and 12 distinct transaction identifiers. The target contains 24 rows after two identical runs.",
            "Compare COUNT(*) with COUNT(DISTINCT transaction_id) on the fixture and the target.",
        ),
        (
            "Decision",
            "design",
            "Design",
            1,
            "Trial a keyed merge. The target should retain one row per transaction identifier on a retry.",
            "The sample feed reuses the same stable identifier on replay.",
        ),
        (
            "Verification",
            "verify",
            "Verify",
            0,
            "I predicted 12 target rows after each merge. The fictional fixture returned 12 on both runs, with identical key sets.",
            "Synthetic fixture: 12 input keys. Compare key sets and counts after both merges.",
        ),
        (
            "Reflection",
            "learn",
            "Reflect",
            0,
            "A successful first run establishes that ingestion works once. Retry safety requires separate evidence.",
            "",
        ),
    ]
    for kind, question, stage, days, content, evidence in records:
        db.add(
            Entry(
                content=content,
                kind=kind,
                question=question,
                stage=stage,
                activity_date=day - timedelta(days=days),
                investigation_id=record.id,
                evidence=evidence,
                example=True,
            )
        )
    return record
