import streamlit as st


def get_grade(mark):
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


st.set_page_config(page_title="Student Grade Manager")
st.title("Student Grade Manager")

if "students" not in st.session_state:
    st.session_state.students = []
students = st.session_state.students

with st.form("add_student", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, step=1)
    submitted = st.form_submit_button("Add")

if submitted:
    name = name.strip()
    if not name:
        st.error("Enter a student name.")
    elif not 0 <= mark <= 100:
        st.error("Mark must be between 0 and 100.")
    else:
        students.append({"Name": name, "Mark": mark, "Grade": get_grade(mark)})

if students:
    st.table(students)
    marks = [student["Mark"] for student in students]
    average = sum(marks) / len(marks)
    average_column, highest_column, lowest_column = st.columns(3)
    average_column.metric("Average", f"{average:.1f}")
    highest_column.metric("Highest", max(marks))
    lowest_column.metric("Lowest", min(marks))
else:
    st.info("Add a student to see the class results.")
