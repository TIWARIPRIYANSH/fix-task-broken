import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_content():
    """The report file contains the correct statistics."""
    report_path = Path("/app/report.json")
    try:
        with open(report_path) as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        assert False, f"report.json is not valid JSON: {e}"

    assert "total_requests" in data, "missing 'total_requests' key in report.json"
    assert "unique_ips" in data, "missing 'unique_ips' key in report.json"
    assert "top_path" in data, "missing 'top_path' key in report.json"

    assert data["total_requests"] == 6, f"expected total_requests to be 6, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"expected unique_ips to be 3, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"expected top_path to be '/index.html', got {data['top_path']}"
