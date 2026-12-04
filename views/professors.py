import streamlit as st

#function
def show_professors():
    with st.container(border=True):
        st.header("👨‍🏫Welcome to professor portal")
        
        #professors login entry 
        name=st.text_input("Enter Professor Name")
        user_name=st.text_input("Enter User name")
        pass_word=st.text_input("Enter Pass word")
        subject=st.text_input("Subject Teaching")
        col1,col2,col3,col4=st.columns([0.5,1,1,0.5])
        with col2:
            st.write("Create account")
        with col3:
            st.write("Forgot Password")

        #center text allignment
        st.markdown("""
        <style>
        h3 {
            text-align: center;
        }
        </style>
        """,unsafe_allow_html=True
        )
        st.subheader("Operate with Features")

        ##add some features
        col1,col2,col3,col4,col5,col6=st.columns([0.5,1,1,1,1,0.5])
        with col2:
            if st.button("ADD",width=200):
                st.session_state.operation="ADD"
        with col3:
            if st.button("VIEW",width=200):
                st.session_state.operatioon="VIEW"
        with col4:
            st.button("UPDATE",width=200)
        with col5:
            st.button("DELETE",width=200)
                