<div align="center">ClassAttend AI
Smarter Attendance. Simpler Management.
An academic prototype exploring student attendance management through ID-card OCR, computer vision, and a local SQLite database.
<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"></a>
  <a href="https://opencv.org/"><img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"></a>
  <a href="https://www.sqlite.org/"><img src="https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"></a>
</p>
Overview · Features · Workflows · Technology · Installation · Discrete Structures · Privacy
</div>Overview
ClassAttend AI is a student-built attendance management prototype. It provides a Streamlit interface for registering students, extracting text from student ID-card images, enrolling face samples, and managing attendance records.

The project explores two identification approaches:
- ID-card OCR: extracts text from an ID-card image to help identify a registered student.
- Face recognition: uses OpenCV face processing and the traditional Local Binary Patterns Histograms (LBPH) method to compare a captured face with enrolled samples.
[!IMPORTANT]
Research and academic prototype — not a production-ready biometric system. Face-recognition performance has not been established as a general accuracy figure. The LBPH threshold is provisional, and liveness detection is not implemented. Human review should remain part of attendance decisions.

Features
Feature	Description
Student registration	Maintains student details in a local SQLite database.
ID-card text extraction	Uses RapidOCR to extract text, including registration numbers, from ID-card images.
Face enrollment	Stores face-reference samples for registered students.
Face comparison	Uses OpenCV's LBPH implementation to compare a face with enrolled samples.
Attendance records	Stores attendance information in SQLite.
Streamlit interface	Provides a browser-based interface for interacting with the application.


Workflows
The diagrams below show the high-level processing paths. Exact screens and confirmation steps depend on the version of the application being run.
1. ID-card OCR workflow
```mermaid
flowchart TD
    A([Start]) --> B[Provide student ID-card image]
    B --> C[RapidOCR extracts text]
    C --> D[Identify registration number]
    D --> E[Match against registered students]
    E --> F[Review matched student]
    F --> G[(Save attendance record in SQLite)]
```
2. Face-recognition workflow
```mermaid
flowchart TD
    A([Start]) --> B[Capture or provide face image]
    B --> C[OpenCV detects face]
    C --> D[Compare with enrolled face samples]
    D --> E[LBPH returns a distance value]
    E --> F[Review and verify the result]
    F --> G[(Save attendance record in SQLite)]
```
<details>
  <summary><strong>What is LBPH?</strong></summary>  LBPH stands for Local Binary Patterns Histograms. It is a traditional face-recognition technique available through OpenCV.
- It produces a distance value, not a probability or an accuracy percentage.
- A lower distance indicates a closer match.
- The threshold used in this prototype is provisional and needs evaluation with suitable test data.
- LBPH is not a deep-learning neural network.
</details>Technology stack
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
└── data/                              # Local/private; excluded from Git
    ├── classattend.db
    ├── student_ids/
    └── face_references/
The data/ directory is created and used locally. It should not be committed to the repository. Keep the Haar Cascade XML file required by the application in models/. Do not publish student images, face samples, private databases, or trained models containing enrolled identities.
Getting started
Prerequisites
- Python installed on your computer
- Git, if you plan to clone the repository
- A Python version compatible with the packages in requirements.txt
1. Clone the repository
Replace the placeholder with your repository URL:
git clone https://github.com/YOUR-USERNAME/ClassAttend-AI.git
cd ClassAttend-AI
If you already have the project folder on your computer, open that folder and skip this step.
2. Create a virtual environment
Windows — PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Windows — Command Prompt
python -m venv .venv
.venv\Scripts\activate.bat
macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
4. Run the application
streamlit run app.py
Streamlit will display a local URL in the terminal. Open that URL in your browser. On Windows, you may also use run.bat if it is configured for your local environment.
<details>
  <summary><strong>Quick command reference</strong></summary>Task	Windows PowerShell	macOS / Linux
Create environment	python -m venv .venv	python3 -m venv .venv
Activate environment	.\.venv\Scripts\Activate.ps1	source .venv/bin/activate
Install dependencies	pip install -r requirements.txt	pip install -r requirements.txt
Run application	streamlit run app.py	streamlit run app.py


</details>Discrete Structures
ClassAttend AI offers a practical scenario for modeling concepts from Discrete Structures. The following diagram and table describe mathematical models of the application's data and workflow; they do not imply that each concept is implemented as a separate software module.
```mermaid
flowchart LR
    S[Set of students] --> R[Attendance relation]
    C[Set of class sessions] --> R
    R --> G[Bipartite graph model]
    A[Attendance records] --> F[Verification-method function]
    M[Set of methods] --> F
    L[Conditional logic] --> D[Verification decisions]
```
Concept	Mathematical model in the project
Sets	Registered students, class sessions, and verification methods.
Cartesian product	Possible student-session pairs, represented by S × C.
Relations	Recorded present-attendance pairs between students and sessions.
Functions	Mapping an attendance record to its verification method.
Logic	Conditions used during student matching and verification.
Graph theory	A bipartite graph model connecting student vertices to session vertices.
Complexity analysis	A linear search through student records has worst-case time complexity O(n).


[!NOTE]
The attendance relation represents recorded present entries. Do not describe the current system as automatically generating absent records unless that feature has been implemented and tested.

Privacy and responsible use
This application may process sensitive information, including:
- Student names and registration details
- Student ID-card images
- Face-reference images and enrollment samples
- Local SQLite database records
- Face-recognition model data
Keep all real student and biometric data private. The repository's .gitignore should exclude the local data/ directory and other sensitive files.
- Never commit real student ID cards, registration details, face images, biometric samples, database files, credentials, or personal information to a public repository.
- Use fictional records and sample images for demonstrations.
- Obtain informed consent before collecting or processing face images.
- Limit access to biometric data and delete test data when it is no longer needed.
- Do not rely on this prototype as the sole basis for consequential attendance decisions.
<details>
  <summary><strong>What if private data was already pushed to GitHub?</strong></summary>  Adding a file to .gitignore does not remove it from previous commits. If private data has already been pushed, remove it from the repository history before making the repository public. Treat exposed identity or biometric data as compromised and take appropriate steps to protect affected people.
</details>Current limitations
- Face recognition has not been broadly validated across multiple consenting participants and unknown faces.
- The LBPH threshold is provisional; it is not an accuracy percentage or probability.
- LBPH is a traditional recognition method, not a deep-learning model.
- Liveness detection is not implemented.
- Recognition results require human review before consequential attendance decisions.
Contributing
Suggestions and improvements are welcome. Before opening a pull request, check that your changes do not include private student information, local database files, face samples, or other sensitive data.
Contributors
Add each team member's name and contribution here.
License
No license has been specified for this project. Until a license is added, the code remains protected by default copyright rules; others do not automatically receive permission to reuse, modify, or distribute it.
<div align="center">ClassAttend AI
<sub>An academic project prototype built with Python, Streamlit, OCR, OpenCV, and SQLite.</sub>
</div>
