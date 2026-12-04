import streamlit as st

#function
def show_placements():
    with st.container(border=True):
        st.header("🥇Welcome to placements portal🥇")

        #apply placements application form
        name=st.text_input("student name")
        usn=st.text_input("student usn")
        branch=st.text_input("Branch name")
        cgpa=st.slider("CGPA",0.0,10.0)
        skills=st.selectbox(
            "Roles",
            ["AIENG","DATA SCIENCE","ML","DEVOPS","CYBER Security","FULL STACK","GEN AI"]
        )

        #resume upload
        resume=st.file_uploader(
            "Resume",
            type=["pdf","file","jpg"],
            max_upload_size=5
        )
        #text allign center 
        st.markdown("""
        <style>
        h3 {
            text-align: center;
        }
        </style>
        """,unsafe_allow_html=True
        )
        st.subheader("Select Company For Job")
        col1,col2,col3,col4,col5,col6=st.columns([0.5,1,1,1,1,0.5])
        #check box for selecting
        with col2:
            company1=st.checkbox("Google")
        with col3:
            company2=st.checkbox("Microsoft")
        with col4:
            company3=st.checkbox("Amazon")
        with col5:
            company4=st.checkbox("Nvidia")

        col10,col6,col7,col8,col9,col11=st.columns([0.5,1,1,1,1,0.5])
        with col6:
            company5=st.checkbox("Adobe")
        with col7:
            company6=st.checkbox("Deloitte")
        with col8:
            company7=st.checkbox("Tally")
        with col9:
            company8=st.checkbox("Target")
        
        selected_companies=[
            company1,company2,company3,company4,company5,company6,company7,company8
        ]

    #check condition
    if st.button("Submit"):
        if not name or not usn or not branch or not skills or not resume or cgpa==0 or not any(selected_companies):
            st.warning("Please submit details")
        else:
            st.success("💝Thankyou for submit details,goodluck for your job💐")


        

            
       
       
       
       
        
        
       
       
  

        
      