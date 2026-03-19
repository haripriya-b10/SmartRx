from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.routes.prescription import router
import os

app = FastAPI(title="SmartRx API")

# ── CORS ──────────────────────────────────────────────────────────────────────
# Allows the frontend to call the API during local development.
# In production, replace "*" with your actual domain, e.g. ["https://smartrx.io"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── API routes ────────────────────────────────────────────────────────────────
# Register the prescription router BEFORE mounting static files.
# FastAPI checks routes top-to-bottom; the API must be declared first so
# /upload-prescription is never accidentally swallowed by the static handler.
app.include_router(router)

# ── Serve the frontend ────────────────────────────────────────────────────────
# Place index.html (and any other frontend assets) inside a "static/" folder
# at the root of your project:
#
#   SmartRx/
#   ├── main.py
#   ├── static/
#   │   └── index.html          ← the frontend built in the previous step
#   └── app/
#       ├── routes/
#       │   └── prescription.py
#       └── services/
#           └── ...
#
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")

# Only mount static files if the directory exists, so the app still starts
# cleanly during development even if you haven't created the folder yet.
if os.path.isdir(STATIC_DIR):
    # Serve everything inside static/ at the root path.
    # html=True makes FastAPI return index.html for unknown paths (SPA support).
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.get("/", response_class=FileResponse)
    def serve_frontend():
        """Return the main SPA entry point."""
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))

    # Catch-all: any path that isn't an API route returns the SPA so
    # client-side navigation works correctly (e.g. /login, /app).
    @app.get("/{full_path:path}", response_class=FileResponse)
    def spa_fallback(full_path: str):
        index = os.path.join(STATIC_DIR, "index.html")
        return FileResponse(index)

else:
    # Fallback health-check while static/ doesn't exist yet
    @app.get("/")
    def home():
        return {
            "message": "SmartRx API running",
            "note": "Create a 'static/' folder and place index.html inside it to serve the frontend.",
        }
