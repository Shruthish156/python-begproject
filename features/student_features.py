import streamlit as st

#adding students
def add_students():
    st.header("ADD students!!")
    with st.container(border=True):
        name=st.text_input("Enter student1 name")
        usn=st.text_input("Enter student1 USN")
        branch=st.text_input("Enter student1 Branch")
    
    with st.container(border=True):
        name=st.text_input("Enter student2 name")
        usn=st.text_input("Enter student2 USN")
        branch=st.text_input("Enter student2 Branch")
    
    if st.button("Submit"):
        if not name or not usn or not branch:
            st.warning("Enter student details")
        else:
            st.session_state.students.append({
            "Name": name,
            "USN": usn,
            "Branch": branch
            })
            st.success("Successfully Added Student Details")

def view_students():

    if st.session_state.students:
        st.dataframe(st.session_state.students)
    else:
        st.info("No students available")