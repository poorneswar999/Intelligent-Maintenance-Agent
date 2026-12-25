# Intelligent Maintenance Agent

Turns plain-language equipment complaints into a validated category and priority, stores them in MySQL and shows them on a React dashboard.

## Objectives
Classify each complaint (Electrical, Mechanical, Sensor, Unknown), assign priority (Low, Medium, High), return structured JSON, keep history and flag high-risk cases for human inspection.

## Technologies
React, HTML, CSS, JavaScript, Axios (Vite is the build tool) · Python, Flask, Flask-CORS, Pydantic, python-dotenv · Gemini via `google-genai` · MySQL, MySQL Connector · pytest

## Architecture
```
React ──Axios──> Flask (app.py)
                  ├─ models.py      validate input
                  ├─ classifier.py  Gemini (prompt.py) → validate reply
                  └─ database.py    parameterized SQL → MySQL
```
Workflow: receive → validate → classify and prioritise (one Gemini call, JSON schema) → validate with Pydantic → store → return.

## Features
Complaint form with loading, success and error states · colour-coded priority · inspection flag · overview counts · history with ID, time and refresh · health check.

## Folder structure
```
backend/    app, config, classifier, database, prompt, models, tests/, database/schema.sql
frontend/   src/{components,pages,services}
docs/       assumptions, trade-offs, production improvements
samples/    sample input and output
```

## Installation
Needs Python 3.10+, Node.js 20+, MySQL 8 with MySQL Workbench.

### 1. Database
Open your local connection in MySQL Workbench, then **File → Open SQL Script** → `backend/database/schema.sql` → run it (lightning icon). The app also creates the database and table at startup if the MySQL user has permission.

### 2. Gemini key
Create a key in [Google AI Studio](https://aistudio.google.com/apikey). Put it only in `backend/.env`. If the default model is unavailable to your account, set `GEMINI_MODEL` to one that is.

### 3. Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
# edit .env: GEMINI_API_KEY and MYSQL_PASSWORD
python app.py                    # http://127.0.0.1:5000
```

### 4. Frontend (second terminal)
```bash
cd frontend
npm install
cp .env.example .env             # Windows: copy .env.example .env
npm run dev                      # http://localhost:5173
```
Variables starting `VITE_` are public in the browser, so never put secrets there.

## API
| Method and path | Purpose | Responses |
|---|---|---|
| POST `/api/complaints` | Body `{"complaint": "..."}` (5–2000 characters) | 201, 400, 413, 502 invalid AI reply, 503 AI or database down |
| GET `/api/complaints` | All records, newest first | 200, 503 |
| GET `/api/complaints/<id>` | One record | 200, 404, 503 |
| GET `/api/health` | Backend and database status (does not call Gemini) | 200, 503 |

Errors look like `{"error": "message"}`.

```bash
curl -X POST http://127.0.0.1:5000/api/complaints -H "Content-Type: application/json" -d '{"complaint":"Motor wiring is damaged."}'
```
(On Windows use Git Bash for this command.)

## Sample input and output
See `samples/`. Outputs are illustrative, not captured from Gemini; live wording and judgement may differ.

## Testing
```bash
cd backend
python -m pytest
```
Gemini and MySQL are mocked, so no key, cost or server is needed. Tests cover the five example complaints, empty and invalid input, Gemini failure, database failure and invalid AI JSON. They do not measure the model's classification accuracy.

Manual check: with a real key, submit each entry in `samples/sample_input.json` and compare.

## Troubleshooting
| Problem | Fix |
|---|---|
| "AI service is unavailable" | Check key, model name, quota and internet; see the Flask terminal. |
| "Database is unavailable" | Start MySQL; check `.env` credentials; open `/api/health`. |
| Browser cannot reach the server | Start Flask; check `VITE_API_URL` and `CORS_ORIGINS`; restart Vite after editing `.env`. |
| Port 5173 in use | Stop the other process. |

More: [assumptions](docs/assumptions.md), [trade-offs](docs/tradeoffs.md), [production improvements](docs/production_improvements.md).
