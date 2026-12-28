import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
st.title("AI Study Notes & Quiz Generator")
topic = st.text_input("Enter a topic")

if st.button("Generate"):
    key = os.getenv("GROQ_API_KEY")
    if not topic.strip():
        st.warning("Please enter a topic.")
    elif not key:
        st.error("API key is missing.")
    else:
        prompt = (f"Topic: {topic}. Write short study notes, "
                  "then 5 MCQs with 4 options each, "
                  "then an answer key.")
        try:
            with st.spinner("Generating..."):
                res = Groq(api_key=key).chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[{"role": "user", "content": prompt}],
                )
            st.markdown(res.choices[0].message.content)
        except Exception as e:
            st.error(f"Error: {e}")
