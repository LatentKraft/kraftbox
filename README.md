# Idea tester (step 1)

## Setup on Windows (once)
1. Install Python (tick "Add Python to PATH") and Ollama.
2. Open the `idea-tester` folder, click the address bar, type `cmd`, press Enter.
3. Run these one at a time:

        ollama pull qwen2.5-coder:1.5b
        py -m venv .venv
        .venv\Scripts\activate
        pip install -r requirements.txt

## Run
        .venv\Scripts\activate
        streamlit run app.py

Your browser opens the app. Press Ctrl+C in the window to stop it.
