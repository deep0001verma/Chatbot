from dotenv import load_dotenv
load_dotenv()

import streamlit as st 
import os 
import google.generativeai as genai

# Configure the API key
os.environ['GOOGLE_API_KEY'] = "AIzaSyAg3BV89Dt7qWlGrYstnmvP0ysxeCE2-1c"
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load the Gemini Pro model
st.set_page_config(layout="wide")
def show_page():
    model = genai.GenerativeModel('gemini-pro')

    # Initialize session state variables if not already set
    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = []

    if 'input_counter' not in st.session_state:
        st.session_state['input_counter'] = 0

    # Custom CSS for chat container and input field
    st.markdown("""
        <style>
        .container {
            height: 300px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            border: 2px solid #000000;
            padding: 10px;
            margin-bottom: 10px;
        }
        .chat-bubble {
            margin: 5px;
            padding: 10px;
            border-radius: 10px;
        }
        .user-bubble {
            background-color: #000000;  /* Black background for user messages */
            color: #FFFFFF;  /* White text color for better readability */
            text-align: right;
        }
        .bot-bubble {
            background-color: #FFFFFF;  /* White background for bot messages */
            color: #000000;  /* Black text color for bot messages */
            text-align: left;
        }
        .input-container {
            display: flex;
            align-items: center;
        }
        .input-field {
            width: 100%;
            padding: 10px;
            border: 1px solid #000000;
            border-radius: 5px;
            margin-right: 10px;
        }
        .send-button {
            background-color: #000000;
            color: #FFFFFF;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        </style>
        """, unsafe_allow_html=True)

    # Display the chat history container first
    st.subheader("Chatbuddy")
    with st.container():
        for role, text in st.session_state['chat_history']:
            if role == "You":
                st.markdown(f"<div class='chat-bubble user-bubble'>{role}: {text}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='chat-bubble bot-bubble'>{role}: {text}</div>", unsafe_allow_html=True)

    # Create a layout with columns to place the send button inside the input field
    input_col, button_col = st.columns([8, 2])

    with input_col:
        input_text = st.text_input("Write your message" ,key=f"input_{st.session_state['input_counter']}")

    with button_col:
        button = st.button("Send", key="send_button")

    if button and input_text:
        # Generate a response using the model
        response = model.generate_content(input_text)
        
        # Store the user's message and bot's response in chat history
        st.session_state['chat_history'].append(("You", input_text))
        st.session_state['chat_history'].append(("Bot", response.text))
        
        # Increment the input counter to create a new unique key for the next input
        st.session_state['input_counter'] += 1
        
    






