<div align="center">

<img src="assets/banner.svg" alt="ClassAttend AI: Smarter Attendance. Simpler Management." width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
![Status](https://img.shields.io/badge/Status-Academic%20Prototype-1fb5c9?style=for-the-badge)
![Course](https://img.shields.io/badge/Course-Discrete%20Structures-12284c?style=for-the-badge)

**[Overview](#overview) · [Features](#features) · [How it works](#how-it-works) · [Tech stack](#tech-stack) · [Getting started](#getting-started) · [Discrete Structures](#discrete-structures) · [Privacy](#privacy-and-responsible-use) · [Roadmap](#limitations-and-roadmap)**

</div>

<img src="assets/stats.svg" width="100%" alt="At a glance: 2 identification routes, 3 conditions for face attendance, 1 teacher confirmation, local SQLite storage">

## Overview

**ClassAttend AI** is an attendance management prototype built by students at the **University of Baltistan, Skardu** for the **Discrete Structures** course. It replaces slow manual roll calls with a simple browser interface where a teacher can identify a student, review the result and save the attendance record in a local database.

The project offers **two ways to identify a student**:

- 🪪 **ID card OCR:** reads text, such as the registration number, from a photo of the student's ID card using **RapidOCR**, then matches it against registered students.
- 🙂 **Face recognition:** detects a face with **OpenCV** and compares it with enrolled samples using the traditional **LBPH** method.

In both routes, the **teacher reviews and confirms** the match before anything is saved to **SQLite**.

> [!IMPORTANT]
> **This is a research and academic prototype, not a production biometric system.** Face recognition performance has not been established as a general accuracy figure, the LBPH threshold is provisional, and liveness detection is not implemented. Human review must remain part of every attendance decision.

<img src="assets/divider.svg" width="100%" alt="">

## Features

The application focuses on the essentials of attendance management and keeps every record organized and easy to check.

| | Feature | What it does |
|:-:|:--|:--|
| 🧑‍🎓 | **Student registration** | Stores student details in a local SQLite database. |
| 🪪 | **ID card text extraction** | Uses RapidOCR to read text, including registration numbers, from ID card images. |
| 📸 | **Face enrollment** | Saves face reference samples for registered students. |
| 🔍 | **Face comparison** | Uses OpenCV's LBPH implementation to compare a face with enrolled samples. |
| ✅ | **Attendance records** | Saves the student, session, time, method and status. |
| 🛡️ | **Duplicate protection** | A unique rule on `student_id`, `session_date` and `session_name` blocks double entries. |
| 🌐 | **Streamlit interface** | Runs in the browser with no front end setup. |

<img src="assets/divider.svg" width="100%" alt="">

## How it works

Every attendance entry follows one of two routes. Both end with the same two steps: the **teacher confirms** the candidate, and the record is **saved in SQLite**.

<div align="center">
  <img src="assets/pipeline.svg" alt="Animated diagram of both routes. Route A: ID card image, RapidOCR, registration number, find student, teacher confirms, SQLite. Route B: face capture, Haar Cascade, OpenCV LBPH, candidate, teacher confirms, SQLite." width="100%">
</div>

<details>
<summary><b>View the detailed flowcharts</b></summary>

<br>

**Route A: ID card OCR**

```mermaid
flowchart TD
    A([Start]) --> B[Provide student ID card image]
    B --> C[RapidOCR extracts text]
    C --> D[Identify registration number]
    D --> E[Match against registered students]
    E --> F[Teacher reviews matched student]
    F --> G[(Save attendance record in SQLite)]
    style A fill:#12284c,color:#fff
    style G fill:#16a34a,color:#fff
```

**Route B: face recognition**

```mermaid
flowchart TD
    A([Start]) --> B[Capture or provide face image]
    B --> C[Haar Cascade detects face]
    C --> D[Compare with enrolled samples]
    D --> E[LBPH returns a distance value]
    E --> F[Teacher reviews and verifies]
    F --> G[(Save attendance record in SQLite)]
    style A fill:#12284c,color:#fff
    style G fill:#16a34a,color:#fff
```

The exact screens and confirmation steps depend on the version of the application you run.

</details>

<details>
<summary><b>What is LBPH?</b></summary>

<br>

**LBPH** stands for **Local Binary Patterns Histograms**. It is a traditional face recognition technique available in OpenCV, and it works by comparing **texture patterns** in face images.

- It returns a **distance value**, not a probability or an accuracy percentage.
- A **lower distance** means a **closer match**.
- The threshold used in this prototype is **provisional** and still needs evaluation with suitable test data.
- LBPH is **not** a deep learning neural network.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## Tech stack

The prototype is written in **Python** and relies on a small set of well known libraries.

| Technology | Purpose |
|:--|:--|
| 🐍 **Python** | Main programming language |
| 🎈 **Streamlit** | Application interface |
| 🔤 **RapidOCR** | Extracts registration text from ID card images |
| 👁️ **OpenCV** | Image processing, face detection and LBPH support |
| 🧭 **Haar Cascade** | Detects face regions in images |
| 🧬 **LBPH** | Matches faces by comparing texture patterns |
| 🗄️ **SQLite** | Local relational database |
| 🔢 **NumPy** | Numerical and array operations on images |

### Data model

Two tables hold everything. A student can have many attendance records, and the unique rule keeps each student to one record per class session.

```mermaid
erDiagram
    STUDENTS ||--o{ ATTENDANCE : has
    STUDENTS {
        int student_id PK
        string full_name
        string reg_no
        string id_card_image_path
        string face_reference_path
        datetime consent_timestamp
    }
    ATTENDANCE {
        int attendance_id PK
        int student_id FK
        date session_date
        string session_name
        datetime marked_at
        string method
        string status
    }
```

<img src="assets/divider.svg" width="100%" alt="">

## Getting started

You only need **Python** (a version compatible with `requirements.txt`) and **Git** if you plan to clone the repository. Follow the four steps below.

### 1. Clone the repository

Replace the placeholder with your own repository URL. If you already have the project folder, open it and skip this step.

```bash
git clone https://github.com/YOUR-USERNAME/ClassAttend-AI.git
cd ClassAttend-AI
```

### 2. Create a virtual environment

Choose the tab that matches your system.

<details open>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary><b>Windows (Command Prompt)</b></summary>

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

</details>

<details>
<summary><b>macOS and Linux</b></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

Streamlit prints a local URL in the terminal. **Open it in your browser** to use the app. On Windows you can also use `run.bat` if it is configured for your environment.

### Project structure

```text
ClassAttend-AI/
├── app.py                  # Streamlit interface
├── database.py             # SQLite students and attendance
├── id_card_reader.py       # RapidOCR text extraction
├── face_recognition.py     # Haar Cascade and LBPH
├── requirements.txt
├── run.bat
├── README.md
├── .gitignore
├── assets/                 # README banner and animations
├── models/
│   └── haarcascade_frontalface_default.xml
└── data/                   # Local and private, excluded from Git
    ├── classattend.db
    ├── student_ids/
    └── face_references/
```

The `data/` folder is created and used **locally only**. Keep the Haar Cascade file in `models/`, and never publish student images, face samples, private databases or trained models that contain enrolled identities.

<img src="assets/divider.svg" width="100%" alt="">

## Discrete Structures

ClassAttend AI is a practical scenario for applying **Discrete Structures**. The concepts below are **mathematical models** of the application's data and workflow. They do not mean that each concept exists as a separate software module.

```mermaid
flowchart LR
    S[Set of students S] --> R[Attendance relation R_P]
    C[Set of class sessions C] --> R
    R --> G[Bipartite graph model]
    A[Attendance records A] --> F[Verification function v]
    M[Set of methods M] --> F
    L[Conditional logic] --> D[Verification decisions]
```

| Concept | Model in the project |
|:--|:--|
| **Sets** | Registered students $S$, class sessions $C$, and verification methods $M = \{\text{OCR}, \text{Face Recognition}\}$. |
| **Cartesian product** | All possible student and session pairs, written $S \times C$. |
| **Relations** | The recorded present pairs, written $R_P \subseteq S \times C$. |
| **Functions** | Each attendance record maps to its method, written $v : A \to M$. |
| **Logic** | Face attendance requires $P \land Q \land R$. |
| **Graph theory** | A bipartite graph $G = (S \cup C,\ R_P)$ connects student vertices to session vertices. |
| **Complexity analysis** | A linear search through student records takes $O(n)$ time in the worst case. Indexing `reg_no` could speed it up. |

<details>
<summary><b>Example: Cartesian product</b></summary>

<br>

Take $S = \{\text{Ali}, \text{Bilal}\}$ and $C = \{\text{Monday}, \text{Tuesday}\}$. Every possible pairing looks like this:

| $S \times C$ | Monday | Tuesday |
|:--|:--|:--|
| **Ali** | (Ali, Monday) | (Ali, Tuesday) |
| **Bilal** | (Bilal, Monday) | (Bilal, Tuesday) |

$$|S \times C| = 2 \times 2 = 4$$

These are **four possible combinations, not four attendance records.**

</details>

<details>
<summary><b>Example: bipartite graph</b></summary>

<br>

Each edge represents one **recorded present pair**. This graph is only an illustration and is not prototype test data.

```mermaid
graph LR
    subgraph Students
        Ali
        Bilal
    end
    subgraph Sessions
        Monday
        Tuesday
    end
    Ali --- Monday
    Bilal --- Tuesday
```

</details>

<details>
<summary><b>Example: logic</b></summary>

<br>

Face attendance is saved only when **all three conditions** are true:

$$P \land Q \land R$$

| Symbol | Condition |
|:-:|:--|
| $P$ | The student is registered |
| $Q$ | The LBPH distance meets the threshold |
| $R$ | The teacher confirms |

An LBPH distance is a **score**, not a probability, so the project has no separate probability module.

</details>

> [!NOTE]
> The attendance relation $R_P$ holds **recorded present entries only**. The system does **not** automatically create absent records.

<img src="assets/divider.svg" width="100%" alt="">

## Privacy and responsible use

This application can process **sensitive information**, so handle it with care. That includes student names and registration details, ID card images, face reference images and enrollment samples, local SQLite records, and face recognition model data.

Please follow these rules:

- **Never commit** real ID cards, registration details, face images, biometric samples, database files, credentials or personal information to a public repository.
- Use **fictional records and sample images** for demonstrations.
- Get **informed consent** before collecting or processing face images.
- **Limit access** to biometric data and delete test data when you no longer need it.
- Never rely on this prototype as the **only basis** for consequential attendance decisions.

Make sure your `.gitignore` excludes the local `data/` folder and any other sensitive files.

<details>
<summary><b>What if private data was already pushed to GitHub?</b></summary>

<br>

Adding a file to `.gitignore` does **not** remove it from earlier commits. If private data has already been pushed, **remove it from the repository history before making the repository public**. Treat any exposed identity or biometric data as compromised and take steps to protect the people affected.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## Limitations and roadmap

ClassAttend AI is an early prototype, and being clear about its limits is part of the project.

**Current limitations**

- Only **one student** has been enrolled so far, so face recognition has not been validated across multiple consenting participants or unknown faces.
- The **LBPH threshold is provisional**. It is a distance score, not an accuracy percentage or probability.
- LBPH is a **traditional method**, not a deep learning model.
- **Liveness detection is not implemented.**
- Every result needs **teacher confirmation** before it is saved.

**Next steps**

- [ ] Enroll more consenting volunteers
- [ ] Test unknown faces and varied lighting conditions
- [ ] Track missed and incorrect matches, then document the measured results
- [ ] Index `reg_no` to speed up student lookups
- [ ] Explore liveness detection

<img src="assets/divider.svg" width="100%" alt="">

## Contributing

Suggestions and improvements are welcome. Before opening a pull request, check that your changes contain **no** private student information, local database files, face samples or other sensitive data.

## Contributors

| Name | Contribution |
|:--|:--|
| *Add a team member* | *Add their contribution* |

## License

No license has been specified for this project yet. Until one is added, the code is protected by default copyright rules, and others do not automatically receive permission to reuse, modify or distribute it.

<br>

<img src="assets/footer.svg" width="100%" alt="ClassAttend AI, Discrete Structures, University of Baltistan, Skardu">
