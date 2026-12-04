import streamlit as st

#function
def show_students():
    with st.container(border=True):
        st.header("🧑‍🎓Welcome to Students portal")
        st.header("Login page")
        #login credentials
        user_name=st.text_input("Enter user name")
        password=st.text_input("Enter Password")
        if st.button("Submits"):
            if not user_name or not password:
                st.warning("Enter login credential")
            else:
                st.success("Thankyou")
        col1,col2,col3,col4=st.columns([1,1,1,1])
        with col2:
            st.write("Create Account")
        with col3:
            st.write("Forgot Password")

    with st.container(border=True):
        st.markdown("""
        <style>
        h3 {
            text-align: center;
        }
        </style>
        """,unsafe_allow_html=True)
        st.subheader("Operate with Student Details")
        
        col1,col2,col3,col4,col5,col6=st.columns([0.7,1,1,1,1,0.7])
        with col2:
            if st.button("ADD",width=200):
                st.session_state.operation="ADD"
        with col3:
            if st.button("VIEW",width=200):
                st.session_state.operation="VIEW"
        with col4:
            st.button("UPDATE",width=200)
        with col5:
            st.button("DELETE",width=200)




         
    

