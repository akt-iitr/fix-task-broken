import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: the report file /app/report.json exists."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_total_requests():
    """Success criterion 2: report contains total_requests equal to 6."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """Success criterion 3: report contains unique_ips equal to 3."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path():
    """Success criterion 4: report contains top_path equal to /index.html."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')}"
    )
