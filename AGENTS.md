# Repository Guidelines

## Project Structure

BizTalk Antigravity converts Korean drafts into workplace messages tailored to the recipient. Start with [the product overview](.taskmaster/docs/개요서_업무말투변환기.md) for context and [the PRD](.taskmaster/docs/PRD_업무말투변환기.md) for scope, API contracts, and acceptance criteria.

The checkout is at the specification stage. Use the directory layout specified in the PRD.

- `backend/main.py` hosts the FastAPI app. Put endpoints in `routers/`, Upstage integration in `services/`, recipient prompts in `prompts/`, and Pydantic schemas in `models/`.
- `frontend/index.html`, `frontend/css/style.css`, and `frontend/js/app.js` hold the page and static assets. Use HTML, CSS, and vanilla JavaScript.
- `.agents/` and `.codex/` hold project tooling configuration.

## Local Development

Once the backend files are in place, run these PowerShell commands from the repository root with Python 3.11 or later. They create a virtual environment, install dependencies, and start the development server.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
Set-Location backend
..\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
```

Set `UPSTAGE_API_KEY` in the root `.env` for live conversion. Keep credentials out of Git and use placeholders in configuration examples. Use `/docs` on port 8000 for API checks and open `frontend/index.html` in a browser for UI checks.

## Coding Style

Follow the PRD examples with four-space indentation in Python and JavaScript, `snake_case` for Python functions and JSON fields, `PascalCase` for Pydantic models, and `camelCase` for JavaScript functions. Linting and formatter choices are open.

## Testing

Use the PRD’s manual checklist. Check `GET /health` and run `POST /api/convert` for `boss`, `colleague`, `client`, and `team`. Verify 422 responses for invalid requests and 500 responses for provider failures. Exercise loading, error, result, and copy behavior in the browser. Automated test tooling, test naming, and coverage targets are open.

## Commits and Pull Requests

Use a short, descriptive commit subject. In pull requests, summarize the change, list the checks you ran, link any related issue or PRD section, and attach screenshots for visible UI changes.
