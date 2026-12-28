# CampusConnect — Vercel-ready starter

## Included
- Responsive dashboard for desktop, tablet and mobile, using a forest-green, cream and muted-gold colour palette.
- Event create, edit, search and delete.
- Input checks, duplicate-event prevention, registration-capacity checks, and past-date blocking with a clear error message.
- Student registration with duplicate roll-number/email checks per event.
- Organizer-assisted attendance with unique check-in codes.
- Printable participation certificates (Print → Save as PDF).
- Budget/expense summary and CSV report export.
- JSON backup export.
- Python FastAPI health and event-validation endpoints.
- C++ event-rules source module (`cem_engine.cpp`).

## Important limitations
This version saves event, student, attendance and budget data in the current browser's `localStorage`. It is a working prototype, but it is **not shared between different users/devices** and it is not a production database. Export a JSON backup regularly. For a real campus deployment with multiple organizers, connect a hosted database and add authentication/roles.

Attendance codes are displayed for organizer-assisted check-in. A camera-based QR scanner is not included in this build. The C++ source is included for local compilation/demonstration; Vercel runs the Python FastAPI app and does not compile this C++ source automatically.

## Create the GitHub repository
1. Download and extract `CampusConnect_Vercel_Ready.zip`.
2. On GitHub, create a new repository named `CampusConnect`.
3. Open the extracted folder on your computer.
4. Upload the **contents inside the folder**, not the ZIP file itself. The repository root must show `app.py`, `index.html`, `requirements.txt`, `vercel.json`, `cem_engine.cpp`, and `README.md`.
5. Commit the files to the `main` branch.

## Deploy on Vercel
1. Open https://vercel.com/dashboard and choose **Add New → Project**.
2. Import the `CampusConnect` repository from GitHub.
3. Root Directory: `./`
4. Framework should be detected as FastAPI/Python from `requirements.txt` and `app.py`. If asked, choose the FastAPI/Python preset.
5. Leave build/output fields at their detected/default values.
6. Click **Deploy**.
7. Open the deployed URL. Visit `/api/health`; it should return `{"status":"ok","service":"CampusConnect","version":"2.0.0"}`.

## Run locally
Install Python 3.10+, then:
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```
Open http://127.0.0.1:8000

## Compile the C++ module locally
```bash
g++ -std=c++17 cem_engine.cpp -o cem_engine
```
