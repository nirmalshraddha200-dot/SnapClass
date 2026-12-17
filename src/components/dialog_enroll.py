import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase

import time


@st.dialog("Enroll in Subject")
def enroll_dialog():
    st.write("Enter the subject code provided by your teacher.")
    join_code = st.text_input("Subject Code", placeholder="Eg. CS101")

    if st.button("Enroll now", type="primary", width="stretch", key="enroll_now_btn"):
        st.write("STEP 1: Button clicked!")

        if not join_code.strip():
            st.warning("Please enter a subject code.")
            return

        try:
            st.write("STEP 2: Searching subject code...")

            res = (
                supabase.table("subjects")
                .select("subject_id, name, subject_code")
                .ilike("subject_code", join_code.strip())
                .execute()
            )

            st.write("STEP 3: Database response:", res.data)

            if not res.data:
                st.error("Subject code not found!")
                return

            subject = res.data[0]
            student_id = st.session_state.student_data["student_id"]

            st.write("STEP 4: Checking existing enrollment...")

            check = (
                supabase.table("subject_students")
                .select("*")
                .eq("subject_id", subject["subject_id"])
                .eq("student_id", student_id)
                .execute()
            )

            if check.data:
                st.warning("You are already enrolled!")
                return

            st.write("STEP 5: Adding enrollment...")

            result = enroll_student_to_subject(
                student_id, subject["subject_id"]
            )

            st.write("Insert response:", result)
            st.success(f"Successfully enrolled in {subject['name']}!")
            time.sleep(1)
            st.rerun()

        except Exception as e:
            st.error(f"ERROR: {type(e).__name__}: {e}")
