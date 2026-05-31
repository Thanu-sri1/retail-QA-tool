import streamlit as st
from langchain_helper import get_fewshot_db_chain  # Assuming this handles the LangChain logic
import time  # For a fun loading animation

# Set page config for a bold, retail-themed look
st.set_page_config(page_title="Retail Wizard 🛍️", page_icon="🛒", layout="wide")

# Custom CSS for a vibrant, modern aesthetic
st.markdown("""
    <style>
    .main {
        background-color: #f0f4f8;
        font-family: 'Arial', sans-serif;
    }
    .stButton>button {
        background-color: #ff6f61;
        color: white;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #ff4f41;
    }
    .stTextInput>div>input {
        border-radius: 10px;
        border: 2px solid #ff6f61;
        padding: 10px;
    }
    .header {
        color: #2c3e50;
        font-size: 3em;
        text-align: center;
        margin-bottom: 20px;
        font-weight: bold;
    }
    .answer-box {
        background-color: #ffffff;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Title with emoji flair
st.markdown('<div class="header">Retail Wizard 🛍️</div>', unsafe_allow_html=True)
st.write("Ask anything about retail—products, prices, trends, or more! Our AI wizard has the answers! ✨")

# Input section with a playful prompt
with st.form(key='question_form'):
    question = st.text_input(
        "What's on your mind? 🧠",
        placeholder="E.g., What's the best deal on sneakers? 👟",
        help="Type your question and let the Retail Wizard work its magic!"
    )
    submit_button = st.form_submit_button(label="Get Answer! 🚀")

# Process the question
if submit_button and question:
    try:
        # Add a fun loading spinner
        with st.spinner("🪄 The Retail Wizard is conjuring your answer..."):
            time.sleep(1)  # Simulate a brief processing delay for effect
            chain = get_fewshot_db_chain()  # Initialize the LangChain chain
            answer = chain.run(question)  # Get the response

        # Display the answer in a styled box
        st.markdown('<div class="answer-box">', unsafe_allow_html=True)
        st.subheader("Your Answer: 🎉")
        st.write(answer)
        st.markdown('</div>', unsafe_allow_html=True)

        # Fun feedback prompt
        st.balloons()  # Celebrate with balloons!
        st.write("Was this answer helpful? Ask another question or let us know how we did! 😊")

    except Exception as e:
        # Friendly error message
        st.error(f"Oops! The Wizard's spell fizzled... 🪄 Error: {str(e)}")
        st.write("Try rephrasing your question or check back later!")

elif submit_button and not question:
    # Prompt for empty input
    st.warning("Hold on! The Wizard needs a question to work its magic! 🧙‍♂️")