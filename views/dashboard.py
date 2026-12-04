import streamlit as st

#function
def show_dashboard():
    with st.container(border=True):
        st.markdown("""
        <style>
        h1{
            text-align:center;
        }
        </style>
        """,unsafe_allow_html=True)
        st.title("🏠Welcome to Dashboard Page")
        #student
        col1,col2,col3,col4=st.columns([0.5,1,1,0.5])
        with col2:
            with st.container(border=True):
                st.markdown("""
                <style>
                h3{
                text-align:center;
                }
                </style>
                """,unsafe_allow_html=True)
                st.subheader("🧑‍🎓🧑‍🎓")
                st.subheader("STUDENTS")
                
        with col3:
            with st.container(border=True):
                st.markdown("""
                <style>
                h3{
                text-align:center;
                }
                </style>
                """,unsafe_allow_html=True)
                st.subheader("👜💰")
                st.subheader("PLACEMENTS")       

        col0,col1,col2=st.columns([0.5,1,0.5])
        with col1:
            with st.container(border=True):   
                st.markdown("""
                <style>
                h3{
                text-align:center;
                }
                </style>
                """,unsafe_allow_html=True)
                st.subheader("🧑‍🏫🧑‍🏫")
                st.subheader("PROFESSORS")
    

        

    
       
        
            
        
            
    


        
