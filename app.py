from dotenv import load_dotenv
load_dotenv() # loading all the environment variables

import streamlit as st 
import os 
import google.generativeai as genai
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
st.set_page_config(page_title='Want to Ask anything')
def show_page(): 
    model=genai.GenerativeModel('gemini-pro')
    def get_gemini_response(question):
        response=model.generate_content(question)
        return response.text

    st.header("Ask anything from chatbuddy")

    input=st.text_input("Input: ",key='input_text')
    submit=st.button("send")

    ##when submit is clicked
    if submit:
        response=get_gemini_response(input)
        st.subheader("The Response is: ")
        st.write(response)

show_page()        