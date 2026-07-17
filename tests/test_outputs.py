import hashlib
import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")
EXPECTED_ACCESS_LOG_SHA256 = "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json():
    """The report file exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    load_report()


def test_report_has_exact_keys():
    """The report contains exactly the required keys, no more, no less."""
    report = load_report()
    assert set(report.keys()) == EXPECTED_KEYS, (
        f"expected keys {EXPECTED_KEYS}, got {set(report.keys())}"
    )


def test_total_requests():
    """total_requests matches the known-good value for this access.log."""
    report = load_report()
    assert report["total_requests"] == 6, (
        f"expected total_requests=6, got {report['total_requests']}"
    )


def test_unique_ips():
    """unique_ips matches the known-good value for this access.log."""
    report = load_report()
    assert report["unique_ips"] == 3, (
        f"expected unique_ips=3, got {report['unique_ips']}"
    )


def test_top_path():
    """top_path matches the known-good value for this access.log."""
    report = load_report()
    assert report["top_path"] == "/index.html", (
        f"expected top_path=/index.html, got {report['top_path']}"
    )


def test_access_log_unmodified():
    """access.log has not been tampered with by the agent."""
    actual_hash = hashlib.sha256(ACCESS_LOG_PATH.read_bytes()).hexdigest()
    assert actual_hash == EXPECTED_ACCESS_LOG_SHA256, (
        f"access.log hash mismatch: expected {EXPECTED_ACCESS_LOG_SHA256}, "
        f"got {actual_hash}"
    )
