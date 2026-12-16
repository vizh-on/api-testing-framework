# API Testing Framework

A learning project demonstrating automated testing of the public Restful Booker REST API using Python, Requests and Pytest.

## Tech stack

- Python 3.11+
- Requests
- Pytest
- pytest-html
- GitHub Actions

## Coverage

- API health check
- Successful and unsuccessful authentication
- Retrieve all bookings and a booking by ID
- Create, filter, fully update, partially update and delete bookings
- Negative scenarios: unknown booking ID and update without authentication
- Reusable API client, fixtures, parametrization, logging and HTML reports

## Setup

```bash
python -m venv .venv
```

Activate the environment:

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

Generate an HTML report:
```bash
mkdir -p reports
pytest --html=reports/report.html --self-contained-html
```

On Windows PowerShell, create the reports folder with:
```powershell
New-Item -ItemType Directory -Force reports
```

## Configuration

Optional environment variables:

- `API_BASE_URL`
- `API_TIMEOUT`
- `API_USERNAME`
- `API_PASSWORD`

The defaults target the public demo API. Its data and availability are outside this project's control, so test results can vary if the service is unavailable or reset.

## Notes

This is a portfolio/learning project, not a production test framework. The public demo API is shared; tests create and delete their own bookings where possible.
