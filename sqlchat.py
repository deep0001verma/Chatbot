import streamlit as st 
from dotenv import load_dotenv
load_dotenv()

import os
import psycopg2
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
st.set_page_config(page_title="I can retrieve any sql query")

def show_page():
    def get_gemini_response(question,prompt):
        model=genai.GenerativeModel('gemini-pro')
        response=model.generate_content([prompt[0],question])
        return response.text

# Function to retrieve query from sql database
    def read_sql_query(sql,db_name,user_name,pass_word,host_name,port_no):
        conn=psycopg2.connect(
        database = db_name,
        user = user_name,
        password= pass_word,
        host= host_name,
        port=port_no
        )
        cur=conn.cursor()
        cur.execute(sql)
        rows=cur.fetchall()
        conn.commit()
        conn.close()
        for row in rows:
            print(row)
        return rows

    prompt=[
    '''
    You are an expert in converting english questions to SQL query!
    The Sql database has the name Datavisual and table inside is STUDENT and has the following columns - NAME,CLASS,
    SECTION and MARKS \n\n For example, \n Example 1 - How many entries of records are present?,
    the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class ?,
    the SQL command will be something like this this SELECT * FROM STUDENT
    where CLASS = "Data Science";
    also the sql code should not have ``` in beginning or end and sql word in the output 
    '''
    ]  


    st.header("Gemini App to retrieve sql data")

    question=st.text_input("Input: ",key="input")

    submit=st.button("Ask the question")

    if submit:
        response = get_gemini_response(question,prompt)
        print(response)
        data = read_sql_query(response,"Datavisual","Dashdata","Dashdata",
        "localhost","5432")
        st.subheader("The Response is :")
        for row in data:
            print(row) 
            st.header(row)

        