@echo off
cd /d "%~dp0"

if not exist ".env" (
    copy .env.example .env
    echo File .env creato. Aprilo e inserisci la tua API key.
    pause
)

pip install -r requirements.txt --quiet
streamlit run app.py
pause
