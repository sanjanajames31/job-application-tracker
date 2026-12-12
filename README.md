# Job Application Tracker

A full-stack web application built with **Python FastAPI**, **SQLite**, and **Vanilla JavaScript** to organize job applications, monitor hiring stages, store upcoming interview schedules, and view real-time application pipeline statistics.
<img width="1312" height="791" alt="image" src="https://github.com/user-attachments/assets/e5aba072-7e0f-4934-be73-882c73a0dab8" />


## Features

- **Save Job Applications:** Log company names, target roles, current application statuses, and optional interview dates.
- **Track & Filter Statuses:** Update application progress (`Applied`, `Interview`, `Offer`, `Rejected`) inline and filter the list by stage.
- **Store Interview Schedules:** Record and view formatted dates and times for upcoming interviews.
- **Live Pipeline Statistics:** Automatically calculates total applications, scheduled interviews, offers received, and rejections.
- **Interactive API Documentation:** Includes auto-generated Swagger UI (`/docs`) powered by FastAPI and Pydantic validation.

## Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Database & ORM:** SQLite, SQLAlchemy
- **Validation:** Pydantic
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)

## Project Structure

```text
job-application-tracker/
├── database.py          # SQLite database engine & session setup
├── models.py            # SQLAlchemy database table definitions
├── schemas.py           # Pydantic request/response validation schemas
├── main.py              # FastAPI REST endpoints & static file serving
├── requirements.txt     # Project dependencies
├── .gitignore           # Ignored environment & local database files
└── static/

### 2. Create and Activate a Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
& ".\.venv\Scripts\Activate.ps1"
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
uvicorn main:app --reload
```

Once the server is running:
- **Web Dashboard:** Open `http://127.0.0.1:8000` in your browser.
- **Interactive API Docs:** Open `http://127.0.0.1:8000/docs` to test endpoints via Swagger UI.





    └── index.html       # Frontend dashboard UI
