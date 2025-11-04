# AI-Powered Zero Trust Control Access (Prototype)

## Quick Start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python backend\run.py
```

- App runs at: http://127.0.0.1:5000
- Default DB: SQLite file at `instance/app.db` (auto-created)

## Structure
```
backend/
  app/
    __init__.py
    models.py
    risk.py
    routes.py
    templates/
      base.html
      login.html
      register.html
      decision.html
  run.py
requirements.txt
```

## Next milestones
- Swap SQLite → MySQL/Postgres
- Replace risk stub with ML model
- Add Isolation Forest monitoring
- Build Admin Dashboard (React)
