
import streamlit as st
import re

from database import (
    initialize_database,
    add_student,
    get_students,
    mark_attendance,
    get_attendance
)

from id_card_reader import read_id_card

from face_recognition import (
    save_face_sample,
    count_face_samples,
    train_face_model,
    recognize_face
)


# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ClassAttend AI",
    page_icon="🎓",
    layout="wide"
)

initialize_database()

st.title("🎓 ClassAttend AI")
st.caption("AI-Powered Student Attendance System")


# ==========================================
# 2. HELPER FUNCTION
# ==========================================

def normalize_registration(reg_no):

    return re.sub(
        r"[^A-Z0-9]",
        "",
        str(reg_no).upper()
    )


# ==========================================
# 3. SIDEBAR NAVIGATION
# ==========================================

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Enroll Student",
        "ID Card Attendance",
        "Face Enrollment",
        "Live Face Attendance",
        "Attendance"
    ]
)


# ==========================================
# 4. DASHBOARD
# ==========================================

if page == "Dashboard":

    students = get_students()
    records = get_attendance()

    st.subheader("Dashboard")

    col1, col2 = st.columns(2)

    col1.metric(
        "Registered Students",
        len(students)
    )

    col2.metric(
        "Attendance Records",
        len(records)
    )

    st.divider()

    st.subheader("Registered Students")

    if students:

        st.dataframe(
            students,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No students registered yet.")


# ==========================================
# 5. STUDENT ENROLLMENT
# ==========================================

elif page == "Enroll Student":

    st.subheader("Student Enrollment")

    with st.form("enroll_form"):

        name = st.text_input("Full Name")

        reg = st.text_input("Registration Number")

        id_card = st.file_uploader(
            "Student ID Card — Front Side",
            type=["jpg", "jpeg", "png"]
        )

        face = st.file_uploader(
            "Clear Face Photograph",
            type=["jpg", "jpeg", "png"]
        )

        consent = st.checkbox(
            "I consent to storing these images locally for this project."
        )

        submitted = st.form_submit_button(
            "Save Student Profile"
        )

    if submitted:

        if not name.strip() or not reg.strip():

            st.error(
                "Enter your full name and registration number."
            )

        elif not consent:

            st.error(
                "Consent is required before saving images."
            )

        elif not id_card:

            st.error(
                "Please upload your student ID card."
            )

        else:

            try:

                student_id = add_student(
                    name.strip(),
                    reg.strip(),
                    id_card,
                    face
                )

                st.success(
                    f"Student profile saved: {student_id}"
                )

            except ValueError as error:

                st.error(str(error))


# ==========================================
# 6. ID CARD OCR ATTENDANCE
# ==========================================

elif page == "ID Card Attendance":

    st.subheader("🪪 ID Card Attendance")

    st.write(
        "Upload a registered student's ID card. "
        "RapidOCR extracts the registration number "
        "and matches it with the student database."
    )

    st.divider()

    if st.button("Clear Previous Results"):

        for key in [
            "ocr_text",
            "ocr_registration",
            "ocr_card_id",
            "verified_registration"
        ]:

            st.session_state.pop(key, None)

        st.rerun()

    uploaded_card = st.file_uploader(
        "Upload Student ID Card",
        type=["jpg", "jpeg", "png"],
        key="attendance_card"
    )

    if uploaded_card:

        card_bytes = uploaded_card.getvalue()

        st.image(
            card_bytes,
            caption="Uploaded Student ID Card",
            width=400
        )

        if st.button(
            "🔍 Read ID Card",
            type="primary"
        ):

            try:

                with st.spinner("Reading ID card..."):

                    extracted_text, detected_reg = read_id_card(
                        card_bytes
                    )

                    st.session_state["ocr_text"] = extracted_text
                    st.session_state["ocr_registration"] = detected_reg
                    st.session_state["ocr_card_id"] = uploaded_card.name

                    st.session_state.pop(
                        "verified_registration",
                        None
                    )

            except Exception as error:

                st.error(f"OCR Error: {error}")

    if (
        uploaded_card is not None
        and st.session_state.get("ocr_card_id") == uploaded_card.name
        and "ocr_text" in st.session_state
    ):

        st.divider()

        st.subheader("OCR Results")

        st.text_area(
            "Extracted Text",
            value=st.session_state["ocr_text"],
            height=150,
            disabled=True
        )

        detected_reg = st.session_state.get(
            "ocr_registration",
            ""
        )

        if detected_reg:

            st.success(
                f"Registration number detected: {detected_reg}"
            )

        else:

            st.warning(
                "Registration number not detected. Enter it manually."
            )

        registration_number = st.text_input(
            "Verify or Correct Registration Number",
            value=detected_reg,
            key="verified_registration"
        )

        if registration_number.strip():

            clean_reg = normalize_registration(
                registration_number
            )

            all_students = get_students()

            matched_student = None

            for record in all_students:

                saved_reg = normalize_registration(
                    record["Registration No."]
                )

                if clean_reg == saved_reg:

                    matched_student = {
                        "student_id": record["Student ID"],
                        "full_name": record["Name"],
                        "reg_no": record["Registration No."]
                    }

                    break

            if matched_student:

                st.success("Student Successfully Identified!")

                st.subheader("Matched Student")

                st.write(
                    "**Name:**",
                    matched_student["full_name"]
                )

                st.write(
                    "**Registration Number:**",
                    matched_student["reg_no"]
                )

                st.write(
                    "**Student ID:**",
                    matched_student["student_id"]
                )

                session_name = st.text_input(
                    "Class / Session Name",
                    value="Class Demonstration",
                    key="id_attendance_session"
                )

                if st.button(
                    "✅ Confirm and Mark Present",
                    type="primary"
                ):

                    try:

                        if not session_name.strip():
                            raise ValueError(
                                "Enter a class or session name."
                            )

                        mark_attendance(
                            matched_student["student_id"],
                            session_name.strip(),
                            "ID Card OCR"
                        )

                        st.success(
                            f"Attendance marked PRESENT for "
                            f"{matched_student['full_name']}!"
                        )

                    except ValueError as error:

                        st.warning(str(error))

            else:

                st.error(
                    f"No matching student found: {clean_reg}"
                )


# ==========================================
# 7. FACE ENROLLMENT
# ==========================================

elif page == "Face Enrollment":

    st.subheader("📸 Face Enrollment")

    st.write(
        "Capture face samples using your laptop webcam "
        "and associate them with a registered student."
    )

    st.warning(
        "Only capture and store biometric samples with "
        "the student's explicit consent."
    )

    students = get_students()

    if not students:

        st.info("Enroll a student profile first.")

    else:

        selected_student = st.selectbox(
            "Select Registered Student",
            students,
            format_func=lambda student: (
                f"{student['Name']} — "
                f"{student['Registration No.']}"
            )
        )

        student_id = selected_student["Student ID"]

        st.write(
            "**Selected student:**",
            selected_student["Name"]
        )

        st.write(
            "**Registration number:**",
            selected_student["Registration No."]
        )

        st.divider()

        face_consent = st.checkbox(
            "I confirm that this student has consented "
            "to capturing and storing face images locally."
        )

        if face_consent:

            captured_image = st.camera_input(
                "Take a clear face photograph",
                key=f"face_camera_{student_id}"
            )

            if captured_image:

                if st.button(
                    "Save Face Sample",
                    type="primary"
                ):

                    try:

                        saved_path = save_face_sample(
                            student_id,
                            captured_image.getvalue()
                        )

                        st.success(
                            f"Face sample saved: {saved_path.name}"
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Face enrollment error: {error}"
                        )

        else:

            st.info(
                "Confirm consent to enable face enrollment."
            )

        st.divider()

        st.subheader("Face Enrollment Progress")

        sample_count = count_face_samples(student_id)

        st.metric(
            "Saved Face Samples",
            sample_count
        )

        st.progress(
            min(sample_count / 5, 1.0)
        )

        st.caption(
            "Initial target: 5 clear samples with slightly "
            "different natural head positions and expressions."
        )

        if sample_count >= 5:

            st.success(
                "Enough samples collected for initial training."
            )

            if st.button(
                "🧠 Train Face Recognition Model",
                type="primary"
            ):

                try:

                    with st.spinner(
                        "Training face recognition model..."
                    ):

                        total_samples = train_face_model()

                    st.success(
                        f"Model trained successfully using "
                        f"{total_samples} face samples!"
                    )

                except Exception as error:

                    st.error(
                        f"Training error: {error}"
                    )

        else:

            st.info(
                f"Capture {5 - sample_count} more samples "
                "before initial training."
            )


# ==========================================
# 8. LIVE FACE ATTENDANCE
# ==========================================

elif page == "Live Face Attendance":

    st.subheader("📷 Live Face Attendance")

    st.write(
        "Capture a student's face using your webcam. "
        "ClassAttend AI will compare it against the trained "
        "face recognition model."
    )

    st.warning(
        "Face recognition is experimental. Always verify "
        "the student's identity before marking attendance."
    )

    st.divider()

    students = get_students()

    if not students:

        st.info(
            "No students registered. Enroll a student first."
        )

    else:

        # Clear previous recognition result
        if st.button("Clear Previous Recognition"):

            st.session_state.pop(
                "face_attendance_result",
                None
            )

            st.rerun()

        # Select class session
        session_name = st.text_input(
            "Class / Session Name",
            value="Class Demonstration",
            key="face_attendance_session"
        )

        # Capture webcam image
        captured_face = st.camera_input(
            "Capture Student Face",
            key="live_face_camera"
        )

        if captured_face:

            if st.button(
                "🔍 Recognize Student",
                type="primary"
            ):

                try:

                    with st.spinner(
                        "Analyzing face and checking student database..."
                    ):

                        result = recognize_face(
                            captured_face.getvalue()
                        )

                        st.session_state[
                            "face_attendance_result"
                        ] = result

                except FileNotFoundError as error:

                    st.error(
                        f"Recognition model unavailable: {error}"
                    )

                except ValueError as error:

                    st.warning(str(error))

                except Exception as error:

                    st.error(
                        f"Recognition error: {error}"
                    )

        # Display recognition result
        result = st.session_state.get(
            "face_attendance_result"
        )

        if result:

            st.divider()

            st.subheader("Recognition Result")

            if result["recognized"]:

                recognized_student = None

                for student in students:

                    if (
                        student["Student ID"]
                        == result["student_id"]
                    ):

                        recognized_student = student
                        break

                if recognized_student:

                    st.success(
                        "Student matched by the face recognition model."
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Student Name",
                        recognized_student["Name"]
                    )

                    col2.metric(
                        "Registration Number",
                        recognized_student["Registration No."]
                    )

                    st.write(
                        "**Student ID:**",
                        recognized_student["Student ID"]
                    )

                    st.write(
                        "**LBPH Distance:**",
                        result["confidence"]
                    )

                    st.caption(
                        "Lower LBPH distance indicates a closer "
                        "match. This score is not a probability."
                    )

                    st.divider()

                    st.subheader("Teacher Verification")

                    teacher_confirm = st.checkbox(
                        "I have visually verified that the captured "
                        "person is this student.",
                        key="teacher_face_confirmation"
                    )

                    if st.button(
                        "✅ Confirm and Mark Present",
                        type="primary"
                    ):

                        if not teacher_confirm:

                            st.warning(
                                "Please verify the student's identity first."
                            )

                        elif not session_name.strip():

                            st.warning(
                                "Enter a class or session name."
                            )

                        else:

                            try:

                                mark_attendance(
                                    recognized_student["Student ID"],
                                    session_name.strip(),
                                    "Face Recognition"
                                )

                                st.success(
                                    f"Attendance marked PRESENT for "
                                    f"{recognized_student['Name']}!"
                                )

                                st.session_state.pop(
                                    "face_attendance_result",
                                    None
                                )

                            except ValueError as error:

                                st.warning(str(error))

                else:

                    st.error(
                        "The predicted student ID is not registered "
                        "in the current student database."
                    )

            else:

                st.error(
                    "Unknown face or no reliable match found. "
                    "Attendance was not marked."
                )

                st.write(
                    "**LBPH Distance:**",
                    result["confidence"]
                )

                st.info(
                    "Check the lighting, camera position, and face "
                    "enrollment samples. Do not lower the threshold "
                    "just to force a match."
                )


# ==========================================
# 9. ATTENDANCE RECORDS
# ==========================================

elif page == "Attendance":

    st.subheader("📋 Attendance Records")

    records = get_attendance()

    if records:

        st.success(
            f"{len(records)} attendance record(s) found."
        )

        st.dataframe(
            records,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No attendance records yet."
        )
