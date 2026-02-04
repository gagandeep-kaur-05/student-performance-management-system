import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from db import init_db, get_connection

init_db()

st.title("🎓 Student Performance Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Update Marks", "Delete Student", "Analysis"]
)

# ADD STUDENT
if menu == "Add Student":
    st.subheader("Add Student Details")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, step=1)
    subject = st.text_input("Subject")
    marks = st.number_input("Marks", min_value=0, max_value=100)

    if st.button("Add"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students(name, age, subject, marks) VALUES(%s,%s,%s,%s)",
            (name, age, subject, marks)
        )
        conn.commit()
        conn.close()
        st.success("Student added successfully")

# VIEW STUDENTS
elif menu == "View Students":
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    conn.close()

    if not df.empty:
        df["Status"] = df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")
        st.dataframe(df)
    else:
        st.warning("No records found")

#  UPDATE MARKS
elif menu == "Update Marks":
    st.subheader("Update Student Marks")

    student_id = st.number_input("Student ID", min_value=1, step=1)
    new_marks = st.number_input("New Marks", min_value=0, max_value=100)

    if st.button("Update"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE students SET marks=%s WHERE id=%s",
            (new_marks, student_id)
        )
        conn.commit()
        conn.close()
        st.success("Marks updated successfully")

#  DELETE STUDENT 
elif menu == "Delete Student":
    st.subheader("Delete Student Record")

    student_id = st.number_input("Student ID", min_value=1, step=1)

    if st.button("Delete"):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
        conn.commit()
        conn.close()
        st.success("Student deleted successfully")

#  ANALYSIS
elif menu == "Analysis":
    st.subheader("Performance Analysis")

    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students", conn)
    conn.close()

    if df.empty:
        st.warning("No data available")
    else:
        df["Status"] = df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

        # KPIs
        st.write("### Key Metrics")
        st.write("Average Marks:", round(df["marks"].mean(), 2))
        st.write("Pass Percentage:", round((df["Status"] == "Pass").mean() * 100, 2), "%")
        st.write("Top Scorer:", df.loc[df["marks"].idxmax()]["name"])

        # Bar chart
        st.write("### Subject vs Average Marks")
        avg_subject = df.groupby("subject")["marks"].mean()
        plt.figure()
        avg_subject.plot(kind="bar")
        st.pyplot(plt)

        # Pie chart
        st.write("### Pass / Fail Ratio")
        status_count = df["Status"].value_counts()
        plt.figure()
        status_count.plot(kind="pie", autopct="%1.1f%%")
        st.pyplot(plt)
