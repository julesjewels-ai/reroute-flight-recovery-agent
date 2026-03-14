"""Unit tests for the core business logic."""
from src.core.app import RerouteApp

def test_monitor_flight() -> None:
    """Test flight monitoring."""
    app = RerouteApp()
    result = app.monitor_flight("DL456")
    assert result == "Started monitoring flight DL456."
    assert "DL456" in app.active_monitors

def test_auto_rebook() -> None:
    """Test auto rebooking logic."""
    app = RerouteApp()
    assert app.auto_rebook("DL456") is True

def test_file_compensation_claim() -> None:
    """Test compensation claim filing."""
    app = RerouteApp()
    assert app.file_compensation_claim("DL456") is True
