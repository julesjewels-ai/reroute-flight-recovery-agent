# Reroute: Flight Recovery Agent

An automated travel disruption manager for frequent flyers that monitors flights in real-time, instantly auto-rebooks based on stored preferences, and proactively files compensation claims to capture lost payouts.

## Tech Stack

- Python
- React
- PostgreSQL
- Airline Data APIs
- Stripe

## Features

- Real-time Flight Monitoring
- Instant Auto-Rebooking Engine
- Automated Claims Filing (Modular)
- Loyalty Program Routing
- Corporate Expense Integration

## Quick Start

```bash
# Clone and setup
git clone <repo-url>
cd reroute:-flight-recovery-agent
make install

# Run the application
make run
```

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
make install && make test && make run
```

## Development

```bash
make install  # Create venv and install dependencies
make run      # Run the application
make test     # Run tests
make clean    # Remove cache files
```

## Testing

```bash
pytest tests/ -v
```
