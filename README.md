# Network QA Automation Suite

This project is a mock network device status monitor built with Python and FastAPI. It includes a web dashboard, API tests with Postman and Newman, browser UI tests with Playwright and pytest, and automatic test runs with GitHub Actions.

## What Is in This Project

- `app.py` — Runs the FastAPI server and shows the web page where you can view, filter, and change device status (`Online` or `Offline`).
- `postman/Network Device Monitor API Tests.postman_collection.json` — Postman tests that check health endpoints, device data, error responses, and status updates.
- `tests/test_ui.py` — Playwright and pytest browser tests that open the page, filter devices, and change an offline device to online.
- `.github/workflows/qa.yml` — GitHub Actions setup that runs your Newman and pytest tests automatically when you push changes to `main`.
## Project Structure

```text
network-qa-automation-suite/
├── .github/
│   └── workflows/
│       └── qa.yml                                              # GitHub Actions CI workflow (Newman + pytest)
├── postman/
│   └── Network Device Monitor API Tests.postman_collection.json # Postman API test collection
├── tests/
│   └── test_ui.py                                              # Playwright + pytest browser UI tests
├── .gitignore                                                  # Git ignore rules for Python, pytest, and venv
├── app.py                                                      # FastAPI backend and HTML device dashboard
└── README.md                                                   # Project documentation
```

## What You Need Before Starting

- Python 3.10 or newer
- Node.js and npm (used to run Newman)
- Postman Desktop App (optional, if you want to edit or export API tests visually)

## Setup on Your Computer

1. Install Python packages and the Chromium browser for Playwright:

   ```powershell
   py -m pip install fastapi uvicorn pytest playwright pytest-playwright
   py -m playwright install chromium
   ```

2. Install Newman so you can run Postman tests from the terminal:

   ```powershell
   npm install -g newman
   ```

## How to Run the App and Tests

### Step 1: Start the Server

Open a terminal in the project folder and start FastAPI:

```powershell
py -m uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

Keep this terminal running while you run tests.

### Step 2: Run API Tests with Newman

Open a second terminal in the project folder and run:

```powershell
newman run "postman/Network Device Monitor API Tests.postman_collection.json"
```

### Step 3: Run Browser UI Tests with Playwright and pytest

In the second terminal (while the server is still running), run:

```powershell
py -m pytest tests\test_ui.py -v
```

If you want to record new clicks in the browser first, run:

```powershell
py -m playwright codegen http://127.0.0.1:8000 -o tests\test_ui.py
```

*(Device status changes stay in memory while the server runs. Restart the server if you want to reset devices back to their starting status.)*

## Automatic Checks on GitHub

When you push code or open a pull request on `main`, GitHub Actions runs `.github/workflows/qa.yml` to start the app and run both Newman and pytest automatically.
