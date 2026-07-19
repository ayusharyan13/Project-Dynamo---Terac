import json
from pathlib import Path

REPORT = "/app/report.json"


def test_report_exists():
    """Criterion 4: The agent must save a JSON report at /app/report.json."""
    assert Path(REPORT).exists(), f"{REPORT} not found"


def test_total_requests():
    """Criterion 1: Count the total number of requests (expected: 6)."""
    report = json.loads(Path(REPORT).read_text())
    assert report["total_requests"] == 6, (
        f"expected total_requests=6, got {report['total_requests']}"
    )


def test_unique_ips():
    """Criterion 2: Count the number of unique client IP addresses (expected: 3)."""
    report = json.loads(Path(REPORT).read_text())
    assert report["unique_ips"] == 3, (
        f"expected unique_ips=3, got {report['unique_ips']}"
    )


def test_top_path():
    """Criterion 3: Identify the most frequently requested path (expected: /index.html)."""
    report = json.loads(Path(REPORT).read_text())
    assert report["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {report['top_path']}"
    )
