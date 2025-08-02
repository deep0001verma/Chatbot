import streamlit as st 
import os 
from streamlit_option_menu import option_menu
from  dotenv import load_dotenv
load_dotenv()
import app,vision,invoice,chatpdf,sqlchat,modified_ats,youtube_extract,chat

import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
st.set_page_config(page_title='chatbuddy',layout="wide")
# st.session_state={}
selected=None

# st.sidebar.header("Home")
# if st.sidebar.button("Want to Ask Something"):
#     st.session_state.page = app

# if st.sidebar.button("Want to do Chat"):
#     st.session_state.page = 'Page 2'

# if st.sidebar.button("Want to ask using Image"):
#     st.session_state.page = vision

# # Display content based on the selected page
# if 'page' in st.session_state:
#     if st.session_state.page == app:
#         st.header("Have a conversation with chatbuddy")
#         app.show_page()
        
#     elif st.session_state.page == 'Page 2':
#         st.header("Page 2")
#         st.write("This is the content of Page 2.")
#     elif st.session_state.page == vision:
#         st.header("Have a conversation with chaybuddy using image")
#         vision.show_page()
        
with st.sidebar:
    selected=option_menu(
        menu_title="Menu",
        options=["Home Page","Ask Question","Chatting","Chat using Image",
                 "Ask form Invoice","Ask from pdf","Fetch data from existing database",
                 "Want to track your Resume","Youtube Extractor"],
    )      

if selected =="Ask Question":
    app.show_page()

elif selected == "Chatting":
    chat.show_page()

elif selected == "Chat using Image":
    vision.show_page()               

elif selected=="Ask form Invoice":
    invoice.show_page()

elif selected=="Ask from pdf":
    chatpdf.main()    

elif selected=="Fetch data from existing database":
    sqlchat.show_page()    

elif selected=="Want to track your Resume":
    modified_ats.show_page()

elif selected=="Youtube Extractor" :
    youtube_extract.show_page()  

elif selected=="Home Page":
    st.header("Welcome in chatbuddy life")
    st.subheader("Feel free to interact with you buddy")

    