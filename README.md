# Fintrack Expense Analysis

This repository exposes an HTTP endpoint at `/analyze` (served by `main:app`). Follow the steps below to install dependencies, run the server, and submit the required URL in the TDS portal.

Prerequisites
- Python 3.8+ installed
- Git (optional, if cloning a repo)
- Network access to `localhost` on port `8000`

Quick setup and run

1. (Optional) Clone the repository
```bash
git clone <repo-url>
cd <repo-directory>
```

2. Create and activate a virtual environment (recommended)
- Unix / macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
- Windows (PowerShell):
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install requirements
```bash
pip install -r requirements.txt
```

4. Run the server (development mode)
```bash
uvicorn main:app --reload
```
This starts the server on http://127.0.0.1:8000 (same as http://localhost:8000) by default.

Verify the endpoint
- While the server is running, confirm the endpoint is reachable:
```bash
# GET example
curl -v http://localhost:8000/analyze

# POST JSON example (adjust payload to the app)
curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{}'
```

Submit to the TDS portal
- With the server process (the uvicorn command) still running, submit this URL in the TDS portal as your answer:
```
http://localhost:8000/analyze
```
- Keep the server process alive while the portal validates the endpoint.
