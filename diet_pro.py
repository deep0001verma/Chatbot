from dotenv import load_dotenv
load_dotenv() # loading all the environment variables

import streamlit as st 
import os 
from PIL import Image 
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## function to load gemini pro model and get responses
model=genai.GenerativeModel('gemini-1.5-flash')
def get_gemini_response(input,input_prompt,image):
    if input!="":
        response=model.generate_content([input,input_prompt,image])
    else:
        response=model.generate_content([input_prompt,image])
    return response.text

st.set_page_config(page_title='Gemini Image Demo')
st.header("Gemini Application")

input=st.text_input("Input: ",key='input')
input_prompt ='''
You are an expert in nutritionist where you need to see the food items from the image
and calculate the total calories,
Just provide the details in this format 
1. Item 1 - no of calories
2. Item 2 - no of calories
----
----
Finally you can also mention whether the food is healthy or not and also mention the
percentage split of the ratio of carbohydrates, fats, fibres, sugar, protein and others thing
required in our diet.
'''
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image=""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image.resize((300,250)), caption='Uploaded Image.')
    
submit=st.button("Tell me about image")

if submit:
    response=get_gemini_response(input,input_prompt,image)
    st.subheader("The Response is:")
    st.write(response)

