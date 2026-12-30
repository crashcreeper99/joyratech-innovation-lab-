"""Local-first Appraisal Vision evidence recording; no automated diagnosis."""
from dataclasses import dataclass, asdict
from pathlib import Path
import datetime
import json
import sqlite3
import uuid

STATUSES = {"observed", "measured", "hypothesis", "verified", "unknown"}

@dataclass
class Evidence:
    item: str
    details: str
    status: str = "observed"
    source: str = "visual inspection"

    def __post_init__(self):
        if self.status not in STATUSES:
            raise ValueError("Invalid evidence status")
        if not self.item.strip():
            raise ValueError("Evidence item cannot be empty")

def init_db(path="joyra_data/inspections.sqlite3"):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as con:
        con.execute("CREATE TABLE IF NOT EXISTS inspections (id TEXT PRIMARY KEY, created TEXT NOT NULL, title TEXT NOT NULL, payload TEXT NOT NULL)")
    return path

def save_inspection(title, evidence, notes="", image_name="", db_path="joyra_data/inspections.sqlite3"):
    if not title.strip():
        raise ValueError("Inspection title required")
    record = {
        "id": uuid.uuid4().hex[:12],
        "created": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "title": title.strip(), "image_name": image_name, "notes": notes,
        "evidence": [asdict(e) for e in evidence],
    }
    with sqlite3.connect(init_db(db_path)) as con:
        con.execute("INSERT INTO inspections VALUES (?,?,?,?)",
                    (record["id"], record["created"], record["title"], json.dumps(record)))
    return record

def load_inspections(db_path="joyra_data/inspections.sqlite3"):
    with sqlite3.connect(init_db(db_path)) as con:
        rows = con.execute("SELECT payload FROM inspections ORDER BY created DESC").fetchall()
    return [json.loads(r[0]) for r in rows]

def render_report(record):
    def cell(value):
        return str(value).replace("|", r"\|").replace("\n", " ")
    lines = [
        "# Appraisal Vision: " + cell(record["title"]), "",
        "Inspection ID: " + cell(record["id"]), "",
        "Recorded UTC: " + cell(record["created"]), "",
        "Image reference: " + cell(record.get("image_name", "")), "",
        "## Evidence ledger", "",
        "| Item | Detail | Evidence class | Source |",
        "|---|---|---|---|",
    ]
    for e in record.get("evidence", []):
        lines.append("| " + " | ".join(cell(e.get(k, "")) for k in ("item", "details", "status", "source")) + " |")
    lines += ["", "## Notes", "", record.get("notes", "") or "No additional notes.", "",
              "## Limitations", "",
              "- Observations and hypotheses do not prove component identities or faults.",
              "- This is not an electrical safety certification, valuation, or repair warranty.",
              "- Use appropriate safe, de-energized inspection methods.", ""]
    return "\n".join(lines)
