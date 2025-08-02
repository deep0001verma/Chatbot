## Resume Application Tracking System
'''
1. Field to put my JD
2. Upload PDF
3. PDF to image ---> processing ---> Googel Gemini Pro
4. Prompts Template[Multiple Prompts]
''' 
import streamlit as st 
from dotenv import load_dotenv
load_dotenv()

import os 
import io
import base64
from PIL import Image
import pdf2image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input, pdf_content, prompt):
    model=genai.GenerativeModel('gemini-1.5-flash')
    response=model.generate_content([input,pdf_content[0],prompt])
    # pdf_content is in the form of list
    return response.text

def input_pdf_setup(uploaded_file):
    ## Convert the pdf to image
    if uploaded_file is not None:
       images=pdf2image.convert_from_bytes(uploaded_file.read(),  poppler_path=r'C:\Program Files (x86)\poppler\Library\bin')

       first_page=images[0]

       # convert to bytes
       img_byte_arr=io.BytesIO()
       first_page.save(img_byte_arr, format='JPEG')
       img_byte_arr = img_byte_arr.getvalue()

       pdf_parts=[
        {
            "mime_type":"image/jpeg",
            "data": base64.b64encode(img_byte_arr).decode() # encode to base64
        }
        ]
       return pdf_parts
    else:
       raise FileNotFoundError("No file uploaded")
    
## Streamlit App

st.set_page_config(page_title="ATS Resume Expert")
st.header("ATS Tracking System")
input_text=st.text_area("Job Description: ",key=input) 
uploaded_file=st.file_uploader("Upload your resume(pdf)...", type=['pdf'])

if uploaded_file is not None:
    st.write("Pdf uploaded Successfully")

submit1=st.button("Tell Me About the Resume")
submit2=st.button("How can I Improvise my skills")
submit3=st.button("What are the Keywords That are Missing")
submit4=st.button("Percentage match")    

input_prompt1='''
You are an experienced HR with tech experience in the field of any one job role from data Science or Full stack web development or
Big Data Engineering or DEVOPS or Data Analyst, your task is to 
review the provided resume against the job description for this profiles.
Please share your professional evaluation on whether the candidate's profile aligns with the role
Highlight the strengths and weaknesses of the applicant in relation to the specific job requirements.
'''
input_prompt2='''
You are an experienced HR with tech experience in the field of any one job role from data Science or Full stack web development or
Big Data Engineering or DEVOPS or Data Analyst, your role is to scrutinize the resume in light of the job description provided.
Share your insights on the candidate's suitability for the role from an HR perspective.
Additionally, offer advice on enhancing the candidate's skills and identify area where
'''

input_prompt3='''
You are an experienced HR with expertise in the fields of any one job role from data Science or Full stack web development or
Big Data Engineering or DEVOPS or Data Analyst, Your role is to scrutinize the 
candidate's resume in light of the job description provided. 
Identify and list the key keywords or skills that are missing 
from the candidate's resume that are critical for any one job role the job. 
Additionally, offer suggestions on how the candidate can 
incorporate these keywords or skills to better align with the 
job requirements.

'''

input_prompt4='''
You are an experienced HR with expertise in the fields of any one job role form data Science or Full stack web development or
Big Data Engineering or DEVOPS or Data Analyst,. Your role is to evaluate the 
candidate's resume against the job description provided. 
Please calculate and provide the percentage match between the 
candidate's qualifications and the job requirements for one job role. 
Additionally, offer insights on the key strengths and gaps 
identified during your evaluation.
'''

if submit1:
    if uploaded_file is not None:
        pdf_content=input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt1,pdf_content,input_text)
        st.subheader("The Response is :")
        st.write(response)
    else:
        st.write('Please upload the resume')

elif submit2:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt2,pdf_content,input_text)
        st.subheader("The Response is :")
        st.write(response)
    else:
        st.write('Please upload the resume')        

elif submit3:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt3,pdf_content,input_text)
        st.subheader("The Response is :")
        st.write(response)
    else:
        st.write('Please upload the resume')

elif submit4:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response=get_gemini_response(input_prompt4,pdf_content,input_text)
        st.subheader("The Response is :")
        st.write(response)
    else:
        st.write('Please upload the resume')