from dotenv import load_dotenv
load_dotenv() # loading all the environment variables

import streamlit as st 
import os 
from PIL import Image 
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
# st.set_page_config(page_title='Ask Using Image')
## function to load gemini pro model and get responses
def show_page():
    model=genai.GenerativeModel('gemini-1.5-flash')
    def get_gemini_response(input,image):
        if input!="":
            response=model.generate_content([input,image])
        else:
            response=model.generate_content(image)
        return response.text

    st.header("Ask anything using Image")

    input=st.text_input("Input: ",key='input for image')

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    image=""
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image.resize((300,250)), caption='Uploaded Image.')
    
    st.write("If you doesn't provide anything then its tell the image description ")
    submit=st.button("Send")

    if submit:
        response=get_gemini_response(input,image)
        st.subheader("The Response is:")
        st.write(response)

show_page()