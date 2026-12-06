<div align="center">ClassAttend AI
Smarter Attendance. Simpler Management.
An intelligent student attendance management system prototype built with Python, Streamlit, OCR, and computer vision.
<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Project-Academic%20Prototype-0A7B83" alt="Academic prototype">
</p>
Overview · Features · How it works · Tech stack · Setup · Privacy
</div>🧭 Overview
ClassAttend AI explores how OCR and computer vision can support a more organized student-attendance workflow. It provides a Streamlit interface for student registration, ID-card text extraction, face-sample enrollment, and attendance record management.
[!IMPORTANT]
This is an academic prototype, not a validated production attendance system. Face-recognition performance has not been established as a general accuracy figure. The LBPH threshold is provisional, and the system does not include liveness detection.

✨ Features
Feature	What it does
🪪 ID-card OCR	Uses RapidOCR to extract text, including registration numbers, from ID-card images.
👤 Face enrollment and recognition	Uses OpenCV face processing and the traditional LBPH algorithm with enrolled face samples.
📋 Attendance management	Stores student and attendance records in a local SQLite database.
🖥️ Streamlit interface	Provides an interactive web-based interface for using the application.


🔄 How it works
The project has two identification approaches. The diagrams below describe the intended processing paths at a high level.
1. ID-card OCR workflow
```mermaid
flowchart TD
    A([Start]) --> B[Provide student ID-card image]
    B --> C[RapidOCR extracts text]
    C --> D[Read registration number]
    D --> E[Match with registered student]
    E --> F[Continue attendance workflow]
    F --> G[(Store attendance in SQLite)]
```
2. Face workflow
```mermaid
flowchart TD
    A([Start]) --> B[Capture or provide face image]
    B --> C[OpenCV face processing]
    C --> D[Compare with enrolled face samples]
    D --> E[LBPH recognition result]
    E --> F[Human verification in demonstrated workflow]
    F --> G[(Attendance record in SQLite)]
```
<details>
<summary><strong>What does LBPH mean?</strong></summary>LBPH stands for Local Binary Patterns Histograms. It is a traditional face-recognition technique supported by OpenCV. Its comparison output is a distance value, not a probability or an accuracy percentage. A lower distance indicates a closer match. The threshold used by this prototype is provisional and requires testing and calibration.
</details>🧰 Technology stack
Technology	Role in the project
Python	Main programming language
Streamlit	Application interface
RapidOCR	Text extraction from ID-card images
OpenCV	Image processing, face detection, and LBPH support
LBPH	Traditional face-recognition algorithm
SQLite	Local relational database
NumPy	Numerical and array operations


🗂️ Project structure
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
🚀 Getting started
Requirements
- Windows, macOS, or Linux
- A Python version compatible with the packages listed in requirements.txt
- Git (for cloning the repository)
1. Clone the repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ClassAttend-AI
If you are setting up from your existing local project folder, skip this step.
2. Create a virtual environment
Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Windows Command Prompt
python -m venv .venv
.venv\Scripts\activate.bat
3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
4. Launch the application
streamlit run app.py
On Windows, you can also use the supplied run.bat file if it is configured for the project's virtual environment.
<details>
<summary><strong>Quick command reference</strong></summary>Task	Command
Create environment	python -m venv .venv
Activate (PowerShell)	\.venv\Scripts\Activate.ps1
Install packages	pip install -r requirements.txt
Start application	streamlit run app.py


</details>📐 Discrete Structures connection
ClassAttend AI provides a practical scenario for modeling concepts from Discrete Structures. These are mathematical models of the application's data and workflow.
```mermaid
flowchart LR
    S[Set of students] --> R[Attendance relation]
    C[Set of class sessions] --> R
    R --> G[Bipartite graph model]
    A[Attendance records] --> F[Verification-method function]
    M[Set of methods] --> F
    L[Conditional logic] --> D[Verification decisions]
```
Concept	How it models the project
Sets	Students, class sessions, and verification methods
Cartesian product	Possible student-session pairs, represented by S × C
Relations	Recorded present-attendance pairs between students and sessions
Functions	Mapping each attendance record to its verification method
Logic	Conditions used in matching and confirmation steps
Graph theory	A bipartite model connecting student vertices to session vertices
Complexity analysis	Student lookup by linear search has worst-case time complexity O(n)


[!NOTE]
The present-attendance relation represents recorded present entries. The application should not be described as automatically generating absent records unless that functionality is implemented.

🔐 Privacy & responsible use
The application may create or use local files containing:
- SQLite database records
- Student ID-card images and registration details
- Face-reference images and enrollment samples
- Trained face-recognition data
Keep these files private and local. The .gitignore file is intended to exclude the data/ directory and other sensitive files from Git.
- Never upload real student ID cards, registration details, face images, biometric samples, database files, API keys, or personal information to a public GitHub repository.
- Use fictional test records and synthetic/sample images when sharing demonstrations.
- Obtain informed consent before collecting or processing face images.
- Restrict access to biometric data and delete test data when it is no longer needed.
- Do not use this prototype as the sole basis for consequential attendance decisions.
<details>
<summary><strong>Already pushed private data to GitHub?</strong></summary>Adding a file to .gitignore does not remove it from previous commits. Stop and remove exposed private data from the repository history before making the repository public. If real biometric or identity data was exposed, treat it as compromised and notify affected people as appropriate.
</details>⚠️ Current limitations
- Face recognition needs broader evaluation with multiple consenting participants and unknown faces.
- The LBPH threshold is provisional; it is not an accuracy percentage or probability.
- LBPH is a traditional method, not a deep-learning neural network.
- Liveness detection is not implemented.
- Recognition should be subject to human/teacher verification in the demonstrated workflow.
🤝 Contributing
Suggestions and improvements are welcome. Before submitting changes, please ensure that no private student information, database files, or biometric data are included.
👥 Contributors
Add the project team members and their contributions here.
📄 License
No license has been specified yet. Until a license is added, normal copyright applies and others do not automatically receive permission to reuse this code.
<div align="center">ClassAttend AI · Academic project prototype

<sub>Built with Python, Streamlit, OCR, OpenCV, and SQLite.</sub>
</div>
