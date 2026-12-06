
import cv2
import numpy as np
import json

from pathlib import Path
from database import FACE_DIR


# ==================================================
# 1. PROJECT PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

FACE_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = FACE_DIR / "face_model.yml"
LABELS_PATH = FACE_DIR / "face_labels.json"

CASCADE_FILE = (
    BASE_DIR
    / "models"
    / "haarcascade_frontalface_default.xml"
)


# ==================================================
# 2. LOAD FACE DETECTOR
# ==================================================

if not CASCADE_FILE.exists():
    raise FileNotFoundError(
        "Haar Cascade XML file not found!\n"
        f"Expected location: {CASCADE_FILE}"
    )

face_detector = cv2.CascadeClassifier(
    str(CASCADE_FILE)
)

if face_detector.empty():
    raise RuntimeError(
        "OpenCV could not load the Haar Cascade XML file.\n"
        f"File location: {CASCADE_FILE}"
    )


# ==================================================
# 3. DETECT FACE
# ==================================================

def detect_face(image_bytes):

    image_array = np.frombuffer(
        image_bytes,
        dtype=np.uint8
    )

    image = cv2.imdecode(
        image_array,
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError(
            "Unable to read the captured image."
        )

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    if len(faces) == 0:
        raise ValueError(
            "No face detected. Look directly at the camera "
            "and try again with better lighting."
        )

    if len(faces) > 1:
        raise ValueError(
            "Multiple faces detected. Please use an image "
            "containing only one person."
        )

    x, y, w, h = faces[0]

    face = gray[y:y + h, x:x + w]

    face = cv2.resize(
        face,
        (200, 200)
    )

    face = cv2.equalizeHist(face)

    return face


# ==================================================
# 4. SAVE FACE SAMPLE
# ==================================================

def save_face_sample(student_id, image_bytes):

    face = detect_face(image_bytes)

    student_folder = FACE_DIR / student_id

    student_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    existing_samples = list(
        student_folder.glob("sample_*.jpg")
    )

    sample_number = len(existing_samples) + 1

    sample_path = (
        student_folder / f"sample_{sample_number}.jpg"
    )

    success = cv2.imwrite(
        str(sample_path),
        face
    )

    if not success:
        raise ValueError(
            "Could not save face sample."
        )

    return sample_path


# ==================================================
# 5. COUNT FACE SAMPLES
# ==================================================

def count_face_samples(student_id):

    student_folder = FACE_DIR / student_id

    if not student_folder.exists():
        return 0

    return len(
        list(student_folder.glob("sample_*.jpg"))
    )


# ==================================================
# 6. TRAIN FACE RECOGNITION MODEL
# ==================================================

def train_face_model():

    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "OpenCV face module is unavailable. "
            "Install opencv-contrib-python."
        )

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    labels = []
    label_mapping = {}

    student_folders = sorted(
        folder
        for folder in FACE_DIR.iterdir()
        if folder.is_dir()
    )

    current_label = 0

    for student_folder in student_folders:

        samples = list(
            student_folder.glob("sample_*.jpg")
        )

        if not samples:
            continue

        label_mapping[str(current_label)] = (
            student_folder.name
        )

        for sample_path in samples:

            image = cv2.imread(
                str(sample_path),
                cv2.IMREAD_GRAYSCALE
            )

            if image is not None:

                image = cv2.resize(
                    image,
                    (200, 200)
                )

                faces.append(image)
                labels.append(current_label)

        current_label += 1

    if not faces:
        raise ValueError(
            "No face samples available for training."
        )

    recognizer.train(
        faces,
        np.array(labels, dtype=np.int32)
    )

    recognizer.save(
        str(MODEL_PATH)
    )

    with open(
        LABELS_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            label_mapping,
            file,
            indent=4
        )

    return len(faces)


# ==================================================
# 7. LOAD TRAINED MODEL
# ==================================================

def load_face_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Face model not trained yet."
        )

    if not LABELS_PATH.exists():
        raise FileNotFoundError(
            "Face labels file not found."
        )

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    recognizer.read(
        str(MODEL_PATH)
    )

    with open(
        LABELS_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        label_mapping = json.load(file)

    return recognizer, label_mapping


# ==================================================
# 8. RECOGNIZE STUDENT FACE
# ==================================================

def recognize_face(image_bytes, threshold=65):

    # Load trained model
    recognizer, label_mapping = load_face_model()

    # Detect and prepare face
    face = detect_face(image_bytes)

    # Predict student identity
    predicted_label, confidence = recognizer.predict(face)

    # Get student ID from predicted label
    student_id = label_mapping.get(
        str(predicted_label)
    )

    # Reject unknown or low-confidence matches
    if student_id is None or confidence > threshold:

        return {
            "recognized": False,
            "student_id": None,
            "confidence": round(float(confidence), 2)
        }

    return {
        "recognized": True,
        "student_id": student_id,
        "confidence": round(float(confidence), 2)
    }
