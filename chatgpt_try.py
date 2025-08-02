import streamlit as st
from dotenv import load_dotenv
from PIL import Image
import os
import io
import base64
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input_prompt, image):
    # Convert PIL image to base64 encoded string
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    image_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
    
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content([input_prompt, {"mime_type": "image/jpeg", "data": image_base64}])
    return response.text

st.set_page_config(page_title="Calories Advisor App")
st.header("Calories Advisor App")
uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    submit = st.button("Tell me about the total calories")

    input_prompt = '''
    You are an expert nutritionist. You need to see the food items from the image
    and calculate the total calories. Also, provide the details of every food item with calories intake
    in the following format:
    1. Item 1 - no of calories
    2. Item 2 - no of calories
    ----
    ----
    Finally, mention whether the food is healthy or not and also mention the
    percentage split of the ratio of carbohydrates, fats, fibers, sugar, protein, and other things
    required in our diet.
    '''

    if submit:
        try:
            response = get_gemini_response(input_prompt, image)
            st.header("The response is:")
            st.write(response)
        except Exception as e:
            st.error(f"An error occurred: {e}")
else:
    st.write("Please upload an image to proceed.")
