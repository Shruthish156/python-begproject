import streamlit as st

#adding students
def add_professors():
    st.header("ADD Professors!!")
    with st.container(border=True):
        name=st.text_input("Enter professor name")
        subject=st.text_input("Enter subject name")
        hours=st.text_input("Enter teching time")
    if st.button("Submit"):
        if not name or not subject or not hours:
            st.warning("Submit the professors details")
        else:
            st.session_state.professors.append({
               "Name":name,
               "Subject":subject,
               "Time":hours
            })
            st.success("Successfully added professors details")

#view details
def view_professors():
    if st.session_state.professors:
        st.dataframe(st.session_state.professors)
    else:
        st.info("No professors available")