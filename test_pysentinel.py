
import requests
from unittest.mock import patch, Mock

from checks import DiskSpaceCheck, WebsiteCheck
from alerts import AlertManager


# TEST 1: Disk Space Threshold Logic
def test_disk_space_threshold():
    check = DiskSpaceCheck("D:\\", minimum=10)

    # Simulate 5% free disk space
    with patch("checks.shutil.disk_usage", return_value=(100, 96, 4)):
        result = check.run()

    assert result["status"] == "FAIL"


# TEST 2: Alert Counter
def test_alert_counter(tmp_path):
    alert_file = tmp_path / "alerts.log"

    with patch("alerts.ALERT_FILE", str(alert_file)):
        manager = AlertManager(threshold=2)

        result = {"name": "Test Website", "status": "FAIL"}

        manager.process(result)
        assert not alert_file.exists()

        manager.process(result)
        assert alert_file.exists()

        content = alert_file.read_text(encoding="utf-8")
        assert "ALERT" in content


# TEST 3: Uptime Report Maths
def test_uptime_percentage():
    total_checks = 4
    successful_checks = 3

    uptime = (successful_checks / total_checks) * 100

    assert uptime == 75.0


# TEST 4: Website Failure Using Mock
def test_website_failure():
    check = WebsiteCheck("https://example.com")

    with patch(
        "checks.requests.get",
        side_effect=requests.exceptions.ConnectionError
    ):
        result = check.run()

    assert result["status"] == "FAIL"
    assert result["detail"] == "Connection failed"
