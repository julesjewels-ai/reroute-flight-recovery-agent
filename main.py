"""Main entry point for the Reroute Flight Recovery Agent."""
import argparse
from src.core.app import RerouteApp

def main() -> None:
    parser = argparse.ArgumentParser(description="Reroute: Flight Recovery Agent")
    parser.add_argument("--version", action="version", version="Reroute 0.1.0")
    parser.add_argument("--monitor", type=str, help="Flight number to monitor")
    args = parser.parse_args()
    app = RerouteApp()
    if args.monitor:
        print(app.monitor_flight(args.monitor))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
