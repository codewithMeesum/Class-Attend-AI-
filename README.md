# ClassAttend AI

Local-first attendance prototype for consenting student volunteers.

## First milestone
- Streamlit interface
- Student enrollment form
- Local SQLite database
- Private ID-card and optional face-image storage
- Attendance placeholder

Face recognition and OCR are not enabled yet. First test enrollment using your own profile.

## Windows PowerShell setup

1. Install Python 3.10 or 3.11.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

5. Run:

```powershell
streamlit run app.py
```

## Privacy
Only enroll people who explicitly agree. Keep real ID-card images, face images, and the populated database local. The `data/` folder is excluded from Git. Never commit personal images or the populated database to a public repository. This prototype does not verify liveness or guarantee identity.
