# Skeleton Web App

Two directories: `frontend/` and `backend/`.

## Backend (Flask)

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python app.py  # runs at http://127.0.0.1:5000
```

## Frontend (no frameworks)

Just a single `index.html` that calls the backend.

You can open it directly in your browser, but **recommended** is to serve it locally to avoid any browser quirks:

```bash
cd frontend
python3 -m http.server 8000
# then visit http://127.0.0.1:8000
```

Click "Submit" and you should see the backend respond with `Hello, <name>!`

> Note: The backend sets `Access-Control-Allow-Origin: *` so the frontend can call it even if served from a different port.
