"""Excel reports generated atomically from SQLite event rows."""

from __future__ import annotations

import os
import time
from pathlib import Path
from tempfile import NamedTemporaryFile

from openpyxl import Workbook

from vision_ai.db import Database, EventQuery

EXCEL_COLUMNS = [
    ("Registration number", "plate"),
    ("Vehicle category", "vehicle_type"),
    ("Entry timestamp", "entry_ts"),
    ("Exit timestamp", "exit_ts"),
    ("Event type", "direction"),
    ("Camera information", "camera"),
    ("Unique record ID", "id"),
    ("Verification status", "status"),
]


def _safe(value):
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    if isinstance(value, dict):
        return str(value)
    return "" if value is None else str(value)


def generate_report(
    db: Database,
    out: str | Path,
    *,
    start: float | None = None,
    end: float | None = None,
) -> Path:
    """Write an .xlsx report and atomically replace the destination."""
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Vision AI"
    ws.append([label for label, _ in EXCEL_COLUMNS])

    query = EventQuery(start=start, end=end, limit=1_000_000)
    for event in db.iter_events(query, batch=500):
        camera = event["camera_id"]
        if event.get("camera_name"):
            camera = f"{event['camera_name']} ({camera})"
        row = {
            "plate": event["plate"] or event["plate_candidate"] or "",
            "vehicle_type": event["vehicle_type"],
            "entry_ts": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(event["ts"]))
            if event["direction"] == "IN" else "",
            "exit_ts": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(event["ts"]))
            if event["direction"] == "OUT" else "",
            "direction": event["direction"],
            "camera": camera,
            "id": event["id"],
            "status": event["status"],
        }
        ws.append([_safe(row[key]) for _, key in EXCEL_COLUMNS])

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for column in ws.columns:
        width = min(40, max(len(str(c.value or "")) + 2 for c in column))
        ws.column_dimensions[column[0].column_letter].width = width

    with NamedTemporaryFile(
        prefix=".vision-ai-", suffix=".xlsx", dir=out.parent, delete=False
    ) as temp:
        temp_path = Path(temp.name)
    try:
        wb.save(temp_path)
        os.replace(temp_path, out)
    finally:
        temp_path.unlink(missing_ok=True)
    return out


def generate_scheduled(
    db: Database,
    base: str | Path,
    *,
    now: float | None = None,
) -> dict[str, Path]:
    """Generate current day, month and year reports in the local export layout."""
    now = time.time() if now is None else now
    local = time.localtime(now)
    base = Path(base)
    y, m = local.tm_year, local.tm_mon
    day_start = time.mktime((y, m, local.tm_mday, 0, 0, 0, 0, 0, -1))
    month_start = time.mktime((y, m, 1, 0, 0, 0, 0, 0, -1))
    year_start = time.mktime((y, 1, 1, 0, 0, 0, 0, 0, -1))
    day_end = day_start + 86400
    next_month = time.mktime((y + (m == 12), 1 if m == 12 else m + 1, 1, 0, 0, 0, 0, 0, -1))
    year_end = time.mktime((y + 1, 1, 1, 0, 0, 0, 0, 0, -1))
    paths = {
        "daily": base / "exports" / "Daily" / str(y) / f"{m:02d}"
        / f"vision-ai-daily-{y}-{m:02d}-{local.tm_mday:02d}.xlsx",
        "monthly": base / "exports" / "Monthly" / str(y)
        / f"vision-ai-monthly-{y}-{m:02d}.xlsx",
        "yearly": base / "exports" / "Yearly"
        / f"vision-ai-yearly-{y}.xlsx",
    }
    generate_report(db, paths["daily"], start=day_start, end=day_end)
    generate_report(db, paths["monthly"], start=month_start, end=next_month)
    generate_report(db, paths["yearly"], start=year_start, end=year_end)
    return paths
