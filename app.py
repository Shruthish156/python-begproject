import streamlit as st

#import
from views.dashboard import show_dashboard
from views.students import show_students
from views.placements import show_placements
from views.professors import show_professors
from features.student_features import add_students,view_students
from features.professors_features import add_professors,view_professors

#set page configuration in browser type
st.set_page_config(
    page_title="college management system.com",
    page_icon="🌐",
    layout="wide"
)


if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"

# Initialize student list
if "students" not in st.session_state:
    st.session_state.students = []
#initialise professsor details
if "professors" not in st.session_state:
    st.session_state.professors =[]

with st.sidebar:
    st.title("🎓 College Management")

    #css styling
    st.markdown("""
    <style>
    section[data-testid=stSidebar] h1 {
        margin-button: 5px;
        }
    section[data-testid="stStdebar"] .stButton button{
        background: transparent;
        border: 1px solid green;
        text-align: left;
        font-size :20px;
        padding: 10px;
        colour: white;
        margin: 0;
        }
        
    section[data-testid="stSidebar] .stButton button:hover{
        colour: #00bcd4;
        background: transparent;
        }
        </style>
        """,unsafe_allow_html=True)
    
    if st.button("🏠Dahboard",use_container_width=True):
        st.session_state.menu="Dashboard"

    if st.button("🧑‍🎓Student",use_container_width=True):
        st.session_state.menu="Student"
    
    if st.button("🧑‍🏫Professor",use_container_width=True):
        st.session_state.menu="Professor"

    if st.button("💼Placements",use_container_width=True):
        st.session_state.menu="Placements"

if st.session_state.menu=="Dashboard":
    show_dashboard()
if st.session_state.menu=="Student":
    show_students()
    #add features details
    if "operation" not in st.session_state:
        st.session_state.operation=" "      #it not show any details before clicking the button
    #choose the button
    #calling
    if st.session_state.operation=="ADD":
        add_students()
    if st.session_state.operation=="VIEW":
        view_students()
if st.session_state.menu=="Placements":
    show_placements()
if st.session_state.menu=="Professor":
    show_professors()
    if "operation" not in st.session_state:
        st.session_state.operation=" "
    if st.session_state.operation=="ADD":
        add_professors()
    if st.session_state.operation=="VIEW":
        view_professors()
    
    #THANKYOU


