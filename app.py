import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_generator():
    return pipeline("text-generation", model="gpt2")

generator = load_generator()

st.title("🤖 Text Generation App")

user_input = st.text_area("Enter a prompt for a story or paragraph:")

if st.button("Generate"):
    if user_input and len(user_input) > 5:
        with st.spinner("Generating..."):
            result = generator(user_input, max_length=60, num_return_sequences=1)[0]["generated_text"]
        st.write(result)
    else:
        st.warning("Please enter a longer prompt for better results.")