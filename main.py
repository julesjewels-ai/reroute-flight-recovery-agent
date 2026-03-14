"""Main entry point for the Reroute Flight Recovery Agent."""
import argparse
from src.core.app import RerouteApp

def main() -> None:
    parser = argparse.ArgumentParser(description="Reroute: Flight Recovery Agent")
    parser.add_argument("--version", action="version", version="Reroute 0.1.0")
    parser.add_argument("--monitor", type=str, help="Flight number to monitor")
    parser.add_argument("--rebook", type=str, help="Flight number to auto-rebook")
    parser.add_argument("--claim", type=str, help="Flight number to file compensation claim")
    args = parser.parse_args()
    app = RerouteApp()
    if args.monitor:
        print(app.monitor_flight(args.monitor))
    elif args.rebook:
        print(f"Auto-rebook successful: {app.auto_rebook(args.rebook)}")
    elif args.claim:
        print(f"Compensation claim filed successful: {app.file_compensation_claim(args.claim)}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
