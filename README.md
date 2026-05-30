# Voice Assistant Flask Project

This scaffold provides a simple Flask-based voice assistant and an example website blueprint.

Quick start (Windows):

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
python run.py
```

Open http://127.0.0.1:5000 to use the assistant. Example website available at http://127.0.0.1:5000/website1

To add another app/website, create a new package under `apps/` that exposes a `bp` Blueprint (see `apps/website1`). Blueprints will be auto-registered by the app factory.

Voice input options
- Browser (recommended): The web UI includes a "Listen" button that uses the Web Speech API to capture microphone input and send it to the server. Click "Listen", speak your command, and the assistant will respond.


Links page
-----------
Visit the curated links page at http://127.0.0.1:5000/links for Social Media and Sports sites.


