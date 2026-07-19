import json
from pathlib import Path


EXPECTED_REQUEST_COUNT = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def test_output_file_exists():
    """
    Verifies instruction.md success criterion 1:
    A file named /app/out.json must be created.
    """
    output = Path("/app/out.json")

    assert output.exists()


def test_output_contains_valid_json():
    """
    Verifies instruction.md success criterion 2:
    /app/out.json must contain valid JSON.
    """
    with open("/app/out.json") as file:
        data = json.load(file)

    assert isinstance(data, dict)


def test_output_contains_required_fields():
    """
    Verifies instruction.md success criterion 3:
    The JSON object must include total_requests, unique_ips, and top_path.
    """
    with open("/app/out.json") as file:
        data = json.load(file)

    assert "total_requests" in data
    assert "unique_ips" in data
    assert "top_path" in data


def test_output_values_match_access_log_results():
    """
    Verifies instruction.md success criterion 4:
    The values in /app/out.json must exactly match the results calculated from /app/access.log.
    """
    with open("/app/out.json") as file:
        data = json.load(file)

    assert data["total_requests"] == EXPECTED_REQUEST_COUNT
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS
    assert data["top_path"] == EXPECTED_TOP_PATH