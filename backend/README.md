# FastAPI on Vercel with MongoDB logging

This backend exposes `GET /greet?name=...` and records each greeting to a MongoDB Atlas collection `greetings`.
It is configured to deploy on Vercel and also run locally.

## Files
```
backend_fastapi_vercel_mongo/
├─ api/
│  └─ index.py          # FastAPI app
├─ requirements.txt     # fastapi, uvicorn, motor
├─ vercel.json          # Vercel routes + Python runtime
└─ .env.example         # example env for local dev
```

## Local development
1. Create and activate a virtualenv, then install deps:
   ```bash
   cd backend_fastapi_vercel_mongo
   python3 -m venv .venv
   source .venv/bin/activate             # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Create `.env.local` (not committed) and set credentials:
   ```bash
   cp .env.example .env.local
   # edit .env.local to replace <passwd>
   ```
3. Export env vars (Linux/macOS):
   ```bash
   export $(grep -v '^#' .env.local | xargs)
   python api/index.py                   # http://127.0.0.1:5000
   ```
   On Windows PowerShell, set the variables via `$env:MONGODB_URI="..."` and `$env:DB_NAME="app"`.

4. Test:
   ```bash
   curl 'http://127.0.0.1:5000/greet?name=Alice'
   # -> Hello, Alice!
   ```
   Check your MongoDB collection `greetings` for a new document.

## Deploy to Vercel
1. Push this folder to a GitHub repo.
2. In Vercel: **New Project** → import the repo.
3. In **Settings → Environment Variables**, add:
   - `MONGODB_URI` = `mongodb+srv://vonder2:<passwd>@infinite-adventure.anjunas.mongodb.net/?retryWrites=true&w=majority&appName=infinite-adventure`
   - `DB_NAME` = `app` (or whatever you prefer)
4. Deploy. After deploy:
   ```
   https://<your-project>.vercel.app/greet?name=Alice
   ```

### Notes
- The MongoDB client is created once and reused across invocations, which works well on Vercel's serverless runtime.
- The handler logs `name`, the returned `greeting`, `created_at` (UTC), and simple request metadata.
- If logging fails, the endpoint still returns the greeting; you can change this behavior later.
- Add any indexes you like via MongoDB Atlas if the collection grows.
