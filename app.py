import re

import streamlit as st
from ollama import chat

SYSTEM = """You build simple one-page websites.
Reply with ONE complete HTML file and nothing else.
Put all CSS inside a <style> tag. Do not use external links or images."""


def extract_html(reply):
    """Models often wrap code in ``` fences or add chatter; keep only the page."""
    match = re.search(r"(<!DOCTYPE html.*?</html>|<html.*?</html>)", reply, re.S | re.I)
    return match.group(1) if match else None


st.set_page_config(page_title="Try Before You Subscribe", layout="wide")
st.title("Test your idea for free")
st.caption("Runs on your own computer. A small free model gives a rough preview, "
           "not the quality of a paid tool.")

model = st.sidebar.text_input("Ollama model", "qwen2.5-coder:1.5b")
idea = st.text_area("Describe your idea",
                    placeholder="A website for my college fest with events and timings")

if st.button("Build preview", type="primary"):
    if not idea.strip():
        st.warning("Type your idea first.")
    else:
        try:
            with st.spinner("Building. This can take a few minutes on a small laptop."):
                response = chat(
                    model=model,
                    messages=[{"role": "system", "content": SYSTEM},
                              {"role": "user", "content": idea}],
                    options={"num_ctx": 4096},
                )
            page = extract_html(response.message.content)
            if page:
                st.session_state.page = page
            else:
                st.error("The model didn't return a full page. Try a shorter, clearer idea.")
        except Exception as error:
            st.error(f"Couldn't reach the model. Check that Ollama is running and that "
                     f"you ran: ollama pull {model}\n\nDetails: {error}")

if "page" in st.session_state:
    st.iframe(st.session_state.page, height=600)
    st.download_button("Download page", st.session_state.page, "my_idea.html", "text/html")
