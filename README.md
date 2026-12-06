ClassAttend AI
An intelligent student attendance management system prototype built with Python and Streamlit. It supports student registration, ID-card text extraction using OCR, face-sample enrollment, and attendance record management.
Privacy notice: Real student ID-card images, face-reference images/samples, biometric data, and the local SQLite database are private. They must remain on the local machine and must never be committed to this public repository.

Project overview
ClassAttend AI explores how computer vision can support a more organized attendance workflow:
- ID-card OCR: extracts text, including registration numbers, from student ID-card images using RapidOCR.
- Face enrollment and recognition: uses OpenCV face processing and the LBPH face-recognition algorithm with enrolled face samples.
- Attendance management: stores student and attendance records in a local SQLite database.
- Application interface: provides the user interface through Streamlit.
This is an academic prototype, not a validated production attendance system. Face-recognition performance must be tested with multiple consenting participants and unknown faces before making accuracy claims. The current LBPH threshold is provisional. The system does not include liveness detection.
Technology stack
Technology	Purpose
Python	Main programming language
Streamlit	Application interface
RapidOCR	Text extraction from ID-card images
OpenCV	Image processing, face detection, and LBPH support
LBPH	Traditional face-recognition algorithm
SQLite	Local relational database
NumPy	Numerical and array operations


Project structure
ClassAttend-AI/
├── app.py
├── database.py
├── id_card_reader.py
├── face_recognition.py
├── requirements.txt
├── README.md
├── .gitignore
├── run.bat
├── models/
│   └── haarcascade_frontalface_default.xml
└── data/                         # Local/private; ignored by Git
    ├── classattend.db
    ├── student_ids/
    └── face_references/
The exact contents of models/ may vary. Keep the Haar Cascade XML file required by the application in the repository. Do not commit private face samples, trained models containing enrolled identities, student images, or other biometric data.
Requirements
- Windows, macOS, or Linux
- Python version compatible with the packages in requirements.txt
- Git (for cloning or contributing)
Setup
1. Clone the repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ClassAttend-AI
If you are setting up from your existing local project, skip the clone step.
2. Create and activate a virtual environment
Windows PowerShell:
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Windows Command Prompt:
python -m venv .venv
.venv\Scripts\activate.bat
3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
4. Run the application
streamlit run app.py
On Windows, you can also run the supplied run.bat file if it is configured to use the project's .venv.
Local data and privacy
The application may create or use local files for:
- SQLite database records
- Student ID-card images
- Face-reference images and enrollment samples
- Trained face-recognition data
These files are intentionally excluded from Git by .gitignore. The repository should contain source code, documentation, dependency information, and only non-sensitive assets needed to run the application.

Never upload real student ID cards, registration details, face images, biometric samples, database files, API keys, or personal information to a public GitHub repository. Use fictional test records and synthetic/sample images when sharing demonstrations.

If private data was committed or pushed previously, simply adding it to .gitignore is not enough: it remains in Git history. Stop and remove it from repository history before making the repository public; if it was exposed, treat the data as compromised and notify the affected people as appropriate.
Academic and evaluation notes
The project connects an attendance-management scenario with Discrete Structures through mathematical models such as:
- Sets of students, class sessions, and verification methods
- Cartesian product of students and class sessions
- A present-attendance relation between students and sessions
- A function associating attendance records with verification methods
- Conditional logic for matching and confirmation
- A bipartite graph representation of students and class sessions
- Time-complexity analysis of student lookup
The present-attendance relation represents recorded present entries. The application should not be described as automatically generating absent records unless that functionality is implemented.
Current limitations
- Face recognition needs broader evaluation with multiple consenting participants and unknown faces.
- The LBPH threshold is provisional and is not an accuracy percentage or probability.
- The current face-recognition approach uses traditional LBPH, not a deep-learning neural network.
- Liveness detection is not implemented.
- Recognition should be subject to human/teacher verification in the demonstrated workflow.
Responsible use
Obtain informed consent before collecting or processing face images. Restrict access to local biometric data, retain only what is necessary, and delete test data when it is no longer needed. Do not use the prototype as the sole basis for consequential attendance decisions.
Contributors
Add the names and contributions of the project team members here.
License
No license has been specified yet. Unless a license is added, normal copyright applies and others do not automatically receive permission to reuse this code.
