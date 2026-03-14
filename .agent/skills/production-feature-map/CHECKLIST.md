# Production Readiness Checklist — Reroute: Flight Recovery Agent

> `reroute-flight-recovery-agent` · Python, React, PostgreSQL, Airline Data APIs, Stripe

## Infrastructure & Hardening

- [ ] **P0** — **Outbound HTTP Timeouts**
  - *What*: Enforce strict timeouts on all HTTP requests to prevent the monitoring agent from hanging indefinitely.
  - *Accept*: All requests.get/post calls in the app explicitly define a timeout (e.g., timeout=5.0)
  - *Accept*: Timeout exceptions are caught and logged appropriately
  - *Files*: `src/core/app.py`

- [ ] **P0** — **API Exponential Backoff & Retries**
  - *What*: Implement retry logic for external Airline APIs to handle rate limits and transient network failures.
  - *Accept*: tenacity or urllib3 Retry is used for outbound HTTP calls
  - *Accept*: Configured for up to 3 retries with exponential backoff
  - *Accept*: Logs warning on each retry attempt
  - *Files*: `requirements.txt`, `src/core/app.py`

- [ ] **P0** — **CLI Argument Validation**
  - *What*: Validate user inputs in the CLI strictly before passing them to the application layer to prevent injection.
  - *Accept*: Flight numbers are validated against a strict regex (e.g., ^[A-Z]{2}\d{1,4}$)
  - *Accept*: Invalid flight numbers trigger an immediate argparse error and exit
  - *Files*: `main.py`

- [ ] **P0** — **Database Migrations**
  - *What*: Implement Alembic to manage database schema changes safely across environments.
  - *Accept*: alembic is added to dependencies
  - *Accept*: Initial migration script is generated for the preferences table
  - *Accept*: Makefile includes a 'migrate' command
  - *Files*: `requirements.txt`, `Makefile`, `alembic.ini`

- [ ] **P0** — **Structured JSON Logging**
  - *What*: Replace print statements with Python's logging module outputting JSON for easy ingestion by Datadog/ELK.
  - *Accept*: python-json-logger is installed
  - *Accept*: All print() statements in app.py are replaced with logger.info/error
  - *Accept*: Log outputs include timestamp, level, and flight_number context
  - *Files*: `requirements.txt`, `src/core/logger.py`, `src/core/app.py`, `main.py`

- [ ] **P0** — **Docker Containerization**
  - *What*: Create a production-ready Dockerfile optimized for running the CLI/Daemon.
  - *Accept*: Dockerfile uses a lightweight base image (e.g., python:3.11-slim)
  - *Accept*: Runs as a non-root user
  - *Accept*: virtual environment is correctly configured inside the container
  - *Files*: `Dockerfile`, `.dockerignore`

- [ ] **P1** — **Background Task Queue Setup**
  - *What*: Transition continuous flight monitoring from a blocking CLI process to a Celery worker for scale.
  - *Accept*: Celery and Redis/RabbitMQ dependencies are added
  - *Accept*: monitor_flight is wrapped as a @celery.task
  - *Accept*: CLI can enqueue a monitoring task instead of blocking
  - *Files*: `requirements.txt`, `src/worker.py`, `src/core/app.py`, `main.py`

- [ ] **P1** — **Database Connection Pooling**
  - *What*: Implement connection pooling using SQLAlchemy to handle high volumes of parallel monitoring tasks.
  - *Accept*: SQLAlchemy is added to replace raw psycopg2 connections
  - *Accept*: Engine configured with pool_size=10 and max_overflow=20
  - *Accept*: Database operations are session-managed using context managers
  - *Files*: `requirements.txt`, `src/core/db.py`, `src/core/app.py`

- [ ] **P1** — **CI/CD Pipeline**
  - *What*: Add GitHub Actions workflow to automatically run linting and tests on every Pull Request.
  - *Accept*: .github/workflows/ci.yml triggers on PRs to main
  - *Accept*: Pipeline runs 'make install' and 'make test'
  - *Accept*: Pipeline fails if tests fail
  - *Files*: `.github/workflows/ci.yml`

- [ ] **P1** — **Strict Type Checking**
  - *What*: Enforce type hints across the entire codebase using mypy to prevent runtime errors.
  - *Accept*: mypy is installed
  - *Accept*: Makefile has a 'typecheck' command running 'mypy src/'
  - *Accept*: Code passes type check with --strict flag without errors
  - *Files*: `requirements.txt`, `Makefile`, `src/core/app.py`, `main.py`

- [ ] **P1** — **Graceful Shutdown Handling**
  - *What*: Ensure the monitoring agent catches SIGINT/SIGTERM to cleanly close database connections and API sessions.
  - *Accept*: Signal handlers are registered in main.py
  - *Accept*: Active flight monitoring state is safely flushed to DB before exit
  - *Accept*: No dangling database connections remain after shutdown
  - *Files*: `main.py`, `src/core/app.py`

- [ ] **P1** — **Local Development Compose**
  - *What*: Provide a docker-compose.yml to spin up the required PostgreSQL and Redis infrastructure locally.
  - *Accept*: docker-compose.yml defines a postgres service and a redis service
  - *Accept*: Includes volume mounts for local database persistence
  - *Accept*: Makefile includes 'make dev-env' to start containers
  - *Files*: `docker-compose.yml`, `Makefile`

- [ ] **P2** — **Error Tracking Integration**
  - *What*: Integrate Sentry SDK to automatically capture unhandled exceptions in production.
  - *Accept*: sentry-sdk is installed
  - *Accept*: Sentry initializes in main.py if SENTRY_DSN is present in environment
  - *Accept*: Unhandled API errors show up in the Sentry dashboard
  - *Files*: `requirements.txt`, `main.py`

- [ ] **P2** — **Test Coverage Enforcement**
  - *What*: Integrate pytest-cov to ensure critical business logic remains tested over time.
  - *Accept*: pytest-cov is added to requirements
  - *Accept*: Makefile 'test' target runs with '--cov=src --cov-fail-under=80'
  - *Accept*: CI pipeline rejects PRs that drop coverage below 80%
  - *Files*: `requirements.txt`, `Makefile`

- [ ] **P2** — **Automated Vulnerability Scanning**
  - *What*: Add pip-audit to the CI pipeline to detect insecure Python packages before deployment.
  - *Accept*: pip-audit is installed
  - *Accept*: CI pipeline runs pip-audit against requirements.txt
  - *Accept*: Pipeline fails if known vulnerabilities (CVEs) are found
  - *Files*: `.github/workflows/ci.yml`, `Makefile`


---
*Generated by jules-idea-automation. Items reference actual project files when available.*
