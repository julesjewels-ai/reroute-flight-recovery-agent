"""Core business logic for Reroute."""

class RerouteApp:
    """Main application class for managing flight disruptions."""
    def __init__(self) -> None:
        """Initialize the Reroute application."""
        self.active_monitors: list[str] = []

    def monitor_flight(self, flight_number: str) -> str:
        """Monitor a specific flight for disruptions."""
        self.active_monitors.append(flight_number)
        return f"Started monitoring flight {flight_number}."

    def auto_rebook(self, flight_number: str) -> bool:
        """Automatically rebook a disrupted flight based on preferences."""
        return True

    def file_compensation_claim(self, flight_number: str) -> bool:
        """Proactively file a compensation claim for a disrupted flight."""
        return True
