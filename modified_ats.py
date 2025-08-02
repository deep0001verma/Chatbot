import streamlit as st 
import google.generativeai as genai
import os 
from pypdf import PdfReader
import PyPDF2 as pdf

from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
def show_page():
    def get_gemini_response(input):
        model=genai.GenerativeModel('gemini-pro')
        response=model.generate_content(input)
        # pdf_content is in the form of list
        return response.text

# def input_pdf_text(uploaded_file):
#     reader=pdf.PdfReader(uploaded_file)
#     text=""
#     for page in reader(len(reader.pages)):
#         page=reader.pages[page]
#         text+=str(page.extract_text())
#     return text

    def input_pdf_text(uploaded_file):
        text=""
    # for pdf in pdf_docs:
        # pdf_data = pdf.getvalue()
        reader=pdf.PdfReader(uploaded_file)
        for page in reader.pages:
            text+=page.extract_text()
        return text

    input_prompt='''
    Hey Act like a skilled or very experience ATS(Application Tracking System)
    with a deep understanding of every field like Information Technology (IT) and Software Development,
    Management and Business, Finance and Accounting, Healthcare, Engineering and Manufacturing, Education, 
    Media and Communication, Sales and Marketing, Customer Service and others including job roles like, 
    Software Developer/Engineer,Front-end Developer, Back-end Developer, Full Stack Developer, Mobile App Developer, 
    DevOps Engineer, Data Scientist, Data Analyst, Machine Learning Engineer, big data engineer,
    Cloud Architect, Cybersecurity Analyst, Network Engineer, IT Support Specialist, Systems Analyst, Database Administrator,
    Project Manager, Business Analyst, Product Manager, Operations Manager, Human Resources Manager, 
    Marketing Manager, Sales Manager, Financial Analyst, Account Manager, Customer Relationship Manager,
    Accountant, Auditor, Financial Planner, Investment Banker,
    Tax Consultant, Credit Analyst, Financial Advisor,
    Doctor, Nurse, Pharmacist, Medical Lab Technician, Physiotherapist, Healthcare Administrator, Radiologist, Dentist,
    Mechanical Engineer, Electrical Engineer, Civil Engineer, Chemical Engineer, Quality Control Engineer,
    Production Manager, Industrial Engineer,
    Teacher, Professor, Lecturer, Academic Counselor, Researcher,
    Journalist, Content Writer, Graphic Designer, Social Media Manager, Public Relations Specialist, Video Editor,
    Marketing Executive, Sales Executive, Digital Marketing Specialist, Market Research Analyst, Brand Manager,
    Customer Support Executive, Call Center Agent, Technical Support Specialist, Lawyer, Architect, Interior Designer
    Fashion Designer, Event Manager, Chef, Hotel Manager software engineering,  
    Your task is to evaluate the resume based on the given job description 
    You must consider the job market is very competitve and you should provide
    best assistance for improving the resumes. Assign the percentage matching based
    on jd and the missing keywords with high accuracy
    resume:{text}
    description:{jd}

    I want the response in one single string having the structure 
    {{"JD Match":"%","MissingKeywords:[]","Profile Summary":""}}
    ''' 
    st.title("Smart Application Tracking System")
    st.subheader("Improve Your Resume ATS")
    jd=st.text_area("Paste the Job Description")
    uploaded_file=st.file_uploader("Upload Your Resume",type='pdf',help="Please upload the pdf")
    submit=st.button("Submit")

    if submit:
        if uploaded_file is not None:
            text=input_pdf_text(uploaded_file)
            response=get_gemini_response(input_prompt)
            st.subheader(response)

show_page()            