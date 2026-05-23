from database import (
    add_student,
    view_students,
    search_student,
    delete_student,
    update_student
)

from ml_model import predict_student
from auth import login, logout
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Student Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown(
    """
    <style>

    .main {
        background: linear-gradient(
            to right,
            #0F2027,
            #203A43,
            #2C5364
        );
        color: white;
    }

    .stButton>button {
        background: linear-gradient(
            90deg,
            #FF4B4B,
            #FF6B6B
        );
        color: white;
        border-radius: 12px;
        height: 3em;
        width: 100%;
        font-size: 16px;
        border: none;
        transition: 0.3s;
    }

    .stButton>button:hover {
        transform: scale(1.03);
        background: #ff2e2e;
    }

    .stTextInput>div>div>input {
        border-radius: 12px;
    }

    .stSelectbox>div>div {
        border-radius: 12px;
    }

    .css-1d391kg {
        background-color: #111827;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- LOGIN CHECK ---------------- #

if "logged_in" not in st.session_state:

    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:

    login()

    st.stop()

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🎓 Navigation")

if st.sidebar.button("Logout"):

    logout()

    st.rerun()

menu = st.sidebar.radio(
    "Go To",
    [
    "Dashboard",
    "Add Student",
    "View Students",
    "Update Student",
    "Analytics",
    "AI Predictions"
]
)

# ---------------- FETCH STUDENTS ---------------- #

students = view_students()

if students:

    df = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Name",
            "Roll Number",
            "Department",
            "Marks",
            "Attendance"
        ]
    )

else:

    df = pd.DataFrame(
        columns=[
            "ID",
            "Name",
            "Roll Number",
            "Department",
            "Marks",
            "Attendance"
        ]
    )

# ---------------- DASHBOARD ---------------- #

if menu == "Dashboard":

    st.markdown(
        "<h1 style='text-align: center; color: #FF4B4B;'>"
        "🎓 AI-Powered Smart Student Management System"
        "</h1>",
        unsafe_allow_html=True
    )

    st.subheader("Welcome Anjali ✨")

    total_students = len(df)

    avg_attendance = (
        round(df["Attendance"].mean(), 2)
        if not df.empty else 0
    )

    top_score = (
        df["Marks"].max()
        if not df.empty else 0
    )

    col1, col2, col3 = st.columns(3)

    # TOTAL STUDENTS

    with col1:

        st.markdown(
            f"""
            <div style="
                background:#FF4B4B;
                padding:25px;
                border-radius:15px;
                color:white;
                text-align:center;
            ">
                <h2>👨‍🎓 Total Students</h2>
                <h1>{total_students}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ATTENDANCE

    with col2:

        st.markdown(
            f"""
            <div style="
                background:#1E90FF;
                padding:25px;
                border-radius:15px;
                color:white;
                text-align:center;
            ">
                <h2>📈 Attendance</h2>
                <h1>{avg_attendance}%</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    # TOP SCORE

    with col3:

        st.markdown(
            f"""
            <div style="
                background:#32CD32;
                padding:25px;
                border-radius:15px;
                color:white;
                text-align:center;
            ">
                <h2>🏆 Top Score</h2>
                <h1>{top_score}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.success("System running successfully 🚀")

# ---------------- ADD STUDENT ---------------- #

elif menu == "Add Student":

    st.title("➕ Add Student")

    name = st.text_input("Student Name")

    roll = st.text_input("Roll Number")

    department = st.selectbox(
        "Department",
        ["CSE", "AI/ML", "ECE", "EEE"]
    )

    marks = st.number_input(
        "Marks",
        min_value=0,
        max_value=100,
        value=0
    )

    attendance = st.number_input(
        "Attendance %",
        min_value=0,
        max_value=100,
        value=0
    )

    if st.button("Save Student"):

        if name and roll:

            add_student(
                name,
                roll,
                department,
                marks,
                attendance
            )

            st.success(
                f"{name} added successfully 🎉"
            )

        else:

            st.error("Please fill all fields.")

# ---------------- VIEW STUDENTS ---------------- #

elif menu == "View Students":

    st.title("📋 Student Records")

    search = st.text_input(
        "🔍 Search by Name or Roll Number"
    )

    # SEARCH RESULTS

    if search:

        results = search_student(search)

        search_df = pd.DataFrame(
            results,
            columns=[
                "ID",
                "Name",
                "Roll Number",
                "Department",
                "Marks",
                "Attendance"
            ]
        )

        st.dataframe(
            search_df,
            use_container_width=True
        )

        csv = search_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Student Report",
            data=csv,
            file_name="student_report.csv",
            mime="text/csv"
        )

    else:

        if not df.empty:

            st.dataframe(
                df,
                use_container_width=True
            )

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Student Report",
                data=csv,
                file_name="student_report.csv",
                mime="text/csv"
            )

        else:

            st.warning("No students found.")

    # DELETE STUDENT

    st.subheader("🗑️ Delete Student")

    student_id = st.number_input(
        "Enter Student ID to Delete",
        min_value=1,
        step=1
    )

    if st.button("Delete Student"):

        delete_student(student_id)

        st.success(
            f"Student with ID {student_id} deleted."
        )

        st.rerun()


# ---------------- ANALYTICS ---------------- #

elif menu == "Analytics":

    st.title("📊 Student Analytics Dashboard")

    if not df.empty:

        # PERFORMANCE REPORT

        st.subheader("📄 Performance Report")

        report_df = df[
            [
                "Name",
                "Department",
                "Marks",
                "Attendance"
            ]
        ]

        st.dataframe(
            report_df,
            use_container_width=True
        )

        # MARKS CHART

        st.subheader("📊 Marks Chart")

        st.bar_chart(df["Marks"])

        # ATTENDANCE CHART

        st.subheader("📉 Attendance Chart")

        st.line_chart(df["Attendance"])

        # PIE CHART

        st.subheader("🥧 Pie Chart")

        department_counts = (
            df["Department"].value_counts()
        )

        fig, ax = plt.subplots()

        ax.pie(
            department_counts,
            labels=department_counts.index,
            autopct="%1.1f%%"
        )

        st.pyplot(fig)

        # TOPPER

        st.subheader("🏆 Topper")

        topper = df[
            df["Marks"] == df["Marks"].max()
        ]

        st.success(
            f"{topper.iloc[0]['Name']} "
            f"is the topper with "
            f"{topper.iloc[0]['Marks']} marks 🎉"
        )

    else:

        st.warning("No student data available.")

# ---------------- AI PREDICTIONS ---------------- #

elif menu == "AI Predictions":

    st.title("🤖 AI Performance Prediction")

    if not df.empty:

        predictions = []

        for index, row in df.iterrows():

            marks = row["Marks"]

            attendance = row["Attendance"]

            status = predict_student(
                marks,
                attendance
            )

            predictions.append(status)

        df["AI Prediction"] = predictions

        # STUDENT REPORT

        st.subheader("📄 Student Report")

        report_df = df[
            [
                "Name",
                "Marks",
                "Attendance",
                "AI Prediction"
            ]
        ]

        st.dataframe(
            report_df,
            use_container_width=True
        )

        # RISK STUDENTS

        st.subheader("⚠️ Risk Students")

        risk_students = df[
            df["AI Prediction"] == "At Risk"
        ]

        if len(risk_students) > 0:

            st.error(
                f"{len(risk_students)} "
                f"student(s) are at risk."
            )

            st.dataframe(
                risk_students,
                use_container_width=True
            )

        else:

            st.success(
                "No risk students found 🎉"
            )

    else:

        st.warning(
            "No student data available."
        )

# ---------------- UPDATE STUDENT ---------------- #

elif menu == "Update Student":

    st.title("✏️ Update Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    name = st.text_input("New Name")

    roll = st.text_input("New Roll Number")

    department = st.selectbox(
        "New Department",
        ["CSE", "AI/ML", "ECE", "EEE"]
    )

    marks = st.number_input(
        "New Marks",
        min_value=0,
        max_value=100,
        value=0
    )

    attendance = st.number_input(
        "New Attendance %",
        min_value=0,
        max_value=100,
        value=0
    )

    if st.button("Update Student"):

        update_student(
            student_id,
            name,
            roll,
            department,
            marks,
            attendance
        )

        st.success(
            f"Student {student_id} updated successfully 🎉"
        )

        st.rerun()