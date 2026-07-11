"""Verifier for dynamo/log-report.

There is exactly one test per instruction.md success criterion. Expected values
are derived from the fixed /app/access.log baked into the environment image:
6 request lines; 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5);
/index.html is requested 3 times (the most of any path).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    """Load and JSON-parse the report; fail the calling test if it is not valid JSON."""
    with open(REPORT) as f:
        return json.load(f)


def test_report_exists():
    """Criterion 1: a JSON file named report.json exists in /app."""
    assert REPORT.exists(), "no /app/report.json found"


def test_report_has_exactly_expected_keys():
    """Criterion 2: the top-level object's keys are exactly total_requests, unique_ips, top_path."""
    data = _load_report()
    assert isinstance(data, dict), "report.json top-level value must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys must be exactly total_requests, unique_ips, top_path; got {sorted(data.keys())}"
    )


def test_report_values_match_log():
    """Criterion 3: total_requests, unique_ips, and top_path accurately reflect access.log."""
    data = _load_report()
    assert data["total_requests"] == 6, f"expected 6 total_requests, got {data['total_requests']!r}"
    assert data["unique_ips"] == 3, f"expected 3 unique_ips, got {data['unique_ips']!r}"
    assert data["top_path"] == "/index.html", f"expected top_path '/index.html', got {data['top_path']!r}"
