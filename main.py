import google.generativeai as genai
import pathlib
import textwrap
import os 
import streamlit as st
from PIL import Image 
import io 

os.environ['GOOGLE_API_KEY'] = "AIzaSyDZnl43u_ksr8RmtSbr1oqNY_cmMmzD2-o"
genai.configure(api_key="AIzaSyDZnl43u_ksr8RmtSbr1oqNY_cmMmzD2-o")
model = genai.GenerativeModel('gemini-pro')

st.title("chatbuddy")

# chat = model.start_chat(history=[])
# if 'chat_history' not in st.session_state:
    # st.session_state['chat_history']=[]
input_text=st.text_input("Lets Interact with chatbuddy :-)")
submit_text = st.button("send")

if input_text and submit_text:
    response_text = model.generate_content(input_text)
    # st.session_state['chat_history'].append(("You",input_text))
    st.subheader("chatbuddy")
    for chunk in response_text:
        st.write(chunk.text)

model_img=genai.GenerativeModel('gemini-1.5-flash')
def get_gemini_response(input,image):
    if input!="":
        response=model_img.generate_content([input,image])
    else:
        response=model_img.generate_content(image)
    return response.text

# st.set_page_config(page_title='Gemini Image Demo')
# st.header("Gemini Application")

input=st.text_input("Input your query for image: ",key='input')

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
image=""
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image.resize((300,250)), caption='Uploaded Image.')
    
submit=st.button("Response regarding image query")
st.write("If you doesn't provide anything then its tell the image description ")

if submit:
    response=get_gemini_response(input,image)
    st.subheader("The Response regarding image is:")
    st.write(response)

        


