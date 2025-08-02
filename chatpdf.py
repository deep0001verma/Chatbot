import streamlit as st 
# from PyPDF2 import PdfReader
from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os 
import io

from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
from langchain.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
st.set_page_config("Chat with multiple Pdfs")
def get_pdf_text(pdf_docs):
    text=""
    # for pdf in pdf_docs:
        # pdf_data = pdf.getvalue()
    pdf_reader=PdfReader(pdf_docs)
    for page in pdf_reader.pages:
        text+=page.extract_text()
    return text

# import tempfile

# def get_pdf_text(pdf_docs):
#     text = ""
#     for pdf_file in pdf_docs:
#         with tempfile.NamedTemporaryFile(delete=False) as temp_file:
#             temp_file.write(pdf_file.getvalue())  # Write bytes to temporary file
#             pdf_reader = PdfReader(temp_file.name)  # Use filename for PdfReader
#             for page in pdf_reader.pages:
#                 text += page.extract_text()
#         # Remember to handle temporary file cleanup if needed
#     return text


def get_text_chunks(text):
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=1000)
    chunks=text_splitter.split_text(text)
    return chunks

def get_vector_store(text_chunks):
    embeddings=GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store=FAISS.from_texts(text_chunks,embedding=embeddings)
    vector_store.save_local("faiss_index")

def get_conversational_chain():
    prompt_template='''You are an AI assistant tasked with answering questions based on the content of a given PDF document. 
Use the provided context to answer the question as accurately and in detail as possible. 
If the context does not contain enough relevant information to fully answer the question, 
respond with whatever partial information is available. 


Context:
{context}

Question:
{question}

Answer:
'''
    model=ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)

    prompt=PromptTemplate(template=prompt_template, input_variables=["context","question"]) 
    chain=load_qa_chain(model, chain_type="stuff",prompt=prompt)
    return chain

def user_input(user_question):
    
    embeddings=GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    # user_text = get_pdf_text(user_question)
    # user_text_chunks = get_text_chunks(user_text)
    # get_vector_store(user_text_chunks)
    new_db=FAISS.load_local("faiss_index", embeddings,allow_dangerous_deserialization=True)
    docs=new_db.similarity_search(user_question)

    chain=get_conversational_chain()

    response=chain(
        {
            "input_documents": docs,"question":user_question
        }        
        ,return_only_outputs=True
    )

    print(response)
    st.write("Reply:", response["output_text"])   

def main():
    
    st.header("Chat with Multiple pdf using Gemini")

    user_question = st.text_input("Ask a question from the Pdf files")

    st.subheader("Upload here:")
    pdf_docs = st.file_uploader("Upload your Pdf files and click on the Submit and Process")
    if st.button("Submit & Process"):
        with st.spinner("Processing..."):
            raw_text = get_pdf_text(pdf_docs)
            text_chunks = get_text_chunks(raw_text)
            get_vector_store(text_chunks)
            st.success("Done")

    if user_question:
        user_input(user_question)            

if __name__=="__main__":
    main()                