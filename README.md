<div align="center">

<img src="assets/banner.svg" alt="ClassAttend AI — Smarter Attendance. Simpler Management." width="100%">

<br>

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
![Status](https://img.shields.io/badge/Status-Academic%20Prototype-1fb5c9?style=for-the-badge)
![Course](https://img.shields.io/badge/Course-Discrete%20Structures-12284c?style=for-the-badge)

**[✨ Overview](#-overview) · [🚀 Features](#-features) · [🔄 How it works](#-how-it-works) · [🧰 Tech stack](#-tech-stack) · [📦 Install](#-getting-started) · [📐 Discrete Structures](#-discrete-structures) · [🔒 Privacy](#-privacy--responsible-use)**

</div>

<img src="assets/divider.svg" width="100%" alt="">

## ✨ Overview

**ClassAttend AI** is a student-built attendance prototype. Instead of calling out names, a teacher can identify a student in **two ways** and save the result in a local database:

| 🪪 Route A — ID-card OCR | 🙂 Route B — Face recognition |
|:--|:--|
| Reads text (like the registration number) from a photo of the student's ID card using **RapidOCR**. | Compares a captured face with enrolled samples using **OpenCV + LBPH**. |
| Matches the number against registered students. | Returns a *distance score* for the closest enrolled face. |

In both routes the **teacher reviews and confirms** before anything is saved to **SQLite**.

> [!IMPORTANT]
> **Research and academic prototype, not a production biometric system.**
> Face-recognition performance has not been established as a general accuracy figure, the LBPH threshold is provisional, and liveness detection is not implemented. Human review stays part of every attendance decision.

<img src="assets/divider.svg" width="100%" alt="">

## 🚀 Features

| | Feature | What it does |
|:-:|:--|:--|
| 🧑‍🎓 | **Student registration** | Keeps student details in a local SQLite database. |
| 🪪 | **ID-card text extraction** | RapidOCR pulls text, including registration numbers, from ID-card images. |
| 📸 | **Face enrollment** | Stores face-reference samples for registered students. |
| 🔍 | **Face comparison** | OpenCV's LBPH compares a face against enrolled samples. |
| ✅ | **Attendance records** | Saves student, session, time, method and status in SQLite. |
| 🛡️ | **No duplicates** | A unique `(student_id, session_date, session_name)` constraint blocks double entries. |
| 🌐 | **Streamlit interface** | Browser-based UI, no front-end setup needed. |

<img src="assets/divider.svg" width="100%" alt="">

## 🔄 How it works

<div align="center">
  <img src="assets/pipeline.svg" alt="Animated diagram: Route A (ID card → RapidOCR → registration number → find student → teacher confirms → SQLite) and Route B (face capture → Haar Cascade → LBPH → candidate → teacher confirms → SQLite)" width="100%">
</div>

<details>
<summary><b>🖱️ Click to expand: interactive flowcharts</b></summary>

<br>

**ID-card OCR workflow**

```mermaid
flowchart TD
    A([Start]) --> B[Provide student ID-card image]
    B --> C[RapidOCR extracts text]
    C --> D[Identify registration number]
    D --> E[Match against registered students]
    E --> F[Teacher reviews matched student]
    F --> G[(Save attendance record in SQLite)]
    style A fill:#12284c,color:#fff
    style G fill:#16a34a,color:#fff
```

**Face-recognition workflow**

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

Exact screens and confirmation steps depend on the version you run.

</details>

<details>
<summary><b>🧠 What is LBPH?</b></summary>

<br>

**LBPH** = *Local Binary Patterns Histograms*, a traditional face-recognition method built into OpenCV. It compares **texture patterns** in face images.

- 📏 It outputs a **distance value**, not a probability or accuracy percentage.
- ⬇️ **Lower distance = closer match.**
- 🎚️ The threshold used here is **provisional** and still needs testing with proper data.
- 🚫 It is **not** a deep-learning neural network.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## 🧰 Tech stack

| Technology | Purpose |
|:--|:--|
| 🐍 **Python** | Main programming language |
| 🎈 **Streamlit** | Application interface |
| 🔤 **RapidOCR** | Extracts registration text from ID-card images |
| 👁️ **OpenCV** | Image processing, face detection, LBPH support |
| 🧭 **Haar Cascade** | Detects face regions in images |
| 🧬 **LBPH** | Matches faces by comparing texture patterns |
| 🗄️ **SQLite** | Local relational database |
| 🔢 **NumPy** | Numerical and array operations on images |

### 🗄️ Data model

```mermaid
erDiagram
    STUDENTS ||--o{ ATTENDANCE : "has"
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

> `UNIQUE (student_id, session_date, session_name)` prevents duplicate attendance for the same class session.

<img src="assets/divider.svg" width="100%" alt="">

## 📦 Getting started

**Prerequisites:** Python (compatible with `requirements.txt`) and Git if you plan to clone.

**1️⃣ Clone** *(replace the placeholder with your repo URL)*

```bash
git clone https://github.com/YOUR-USERNAME/ClassAttend-AI.git
cd ClassAttend-AI
```

**2️⃣ Create and activate a virtual environment**

<details open>
<summary><b>🪟 Windows (PowerShell)</b></summary>

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
</details>

<details>
<summary><b>🪟 Windows (Command Prompt)</b></summary>

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```
</details>

<details>
<summary><b>🍎🐧 macOS / Linux</b></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```
</details>

**3️⃣ Install dependencies**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**4️⃣ Run the app**

```bash
streamlit run app.py
```

Streamlit prints a local URL in the terminal; open it in your browser. On Windows you can also use `run.bat` if it's configured for your setup.

### 📁 Project structure

```text
ClassAttend-AI/
├── app.py                  # Streamlit interface
├── database.py             # SQLite students + attendance
├── id_card_reader.py       # RapidOCR text extraction
├── face_recognition.py     # Haar Cascade + LBPH
├── requirements.txt
├── run.bat
├── README.md
├── .gitignore
├── assets/                 # README banner & animations
├── models/
│   └── haarcascade_frontalface_default.xml
└── data/                   # 🔒 local/private, excluded from Git
    ├── classattend.db
    ├── student_ids/
    └── face_references/
```

<img src="assets/divider.svg" width="100%" alt="">

## 📐 Discrete Structures

ClassAttend AI is a practical playground for **Discrete Structures**. The concepts below are *mathematical models* of the app's data and workflow, not separate software modules.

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
| **Cartesian product** | All possible student–session pairs: $S \times C$. |
| **Relations** | Recorded *present* pairs: $R_P \subseteq S \times C$. |
| **Functions** | Each attendance record maps to its method: $v : A \to M$. |
| **Logic** | Face attendance requires $P \land Q \land R$ (see below). |
| **Graph theory** | A bipartite graph $G = (S \cup C,\ R_P)$ connecting students to sessions. |
| **Complexity** | Linear search through student records is $O(n)$ in the worst case. |

<details>
<summary><b>🧮 Worked example: Cartesian product</b></summary>

<br>

With $S = \{\text{Ali}, \text{Bilal}\}$ and $C = \{\text{Monday}, \text{Tuesday}\}$:

| $S \times C$ | Monday | Tuesday |
|:--|:--|:--|
| **Ali** | (Ali, Monday) | (Ali, Tuesday) |
| **Bilal** | (Bilal, Monday) | (Bilal, Tuesday) |

$$|S \times C| = 2 \times 2 = 4$$

These are **four possible combinations, not four attendance records.**

</details>

<details>
<summary><b>🕸️ Worked example: Bipartite graph</b></summary>

<br>

Each edge is one recorded *present* pair. This is an illustration, not prototype test data.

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
<summary><b>🧠 Worked example: Logic</b></summary>

<br>

Face attendance is saved only when **all three** conditions hold:

$$P \land Q \land R$$

| Symbol | Condition |
|:-:|:--|
| $P$ | Student is registered |
| $Q$ | LBPH distance meets the threshold |
| $R$ | Teacher confirms |

</details>

> [!NOTE]
> The attendance relation $R_P$ contains **recorded present entries only**. The system does **not** automatically generate absent records.

<img src="assets/divider.svg" width="100%" alt="">

## 🔒 Privacy & responsible use

This app can handle sensitive data: **student names, registration details, ID-card images, face samples, SQLite records and face-model data.**

- 🚫 Never commit real ID cards, registration details, face images, biometric samples, databases or credentials to a public repo.
- 🎭 Use **fictional records and sample images** for demos.
- 🤝 Get **informed consent** before collecting or processing face images.
- 🔐 Limit access to biometric data and delete test data when finished.
- 👩‍🏫 Never use this prototype as the sole basis for consequential attendance decisions.

<details>
<summary><b>⚠️ What if private data was already pushed to GitHub?</b></summary>

<br>

Adding a file to `.gitignore` does **not** remove it from earlier commits. Remove it from the repository history **before** making the repo public, and treat exposed identity or biometric data as compromised.

</details>

<img src="assets/divider.svg" width="100%" alt="">

## 🚧 Limitations & roadmap

**Current limitations**

- Face recognition has **not** been validated across multiple consenting participants or unknown faces (only one student enrolled so far).
- The LBPH threshold is **provisional**: a distance score, not an accuracy percentage.
- LBPH is a traditional method, not deep learning.
- **No liveness detection**, so photos could potentially fool it.
- Results always need **teacher confirmation**.

**Next steps**

- [ ] Enroll more consenting volunteers
- [ ] Test unknown faces and varied lighting
- [ ] Track missed and incorrect matches, then document measured results
- [ ] Index `reg_no` to speed up lookups
- [ ] Explore liveness detection

<img src="assets/divider.svg" width="100%" alt="">

## 🤝 Contributing

Suggestions and improvements are welcome. Before opening a pull request, make sure your changes contain **no** private student info, local database files, face samples or other sensitive data.

## 👥 Contributors

| Name | Contribution |
|:--|:--|
| *Add name* | *Add contribution* |

## 📄 License

No license is specified yet. Until one is added, the code stays under default copyright: others have no automatic permission to reuse, modify or distribute it.

<br>

<img src="assets/footer.svg" width="100%" alt="ClassAttend AI · Discrete Structures · University of Baltistan, Skardu">
