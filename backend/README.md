# OCR engine
    - Download and install from: https://github.com/UB-Mannheim/tesseract/wiki

cd backend
python -m venv venv
venv\scripts\activate
pip install -r requirements.txt

# Run backend
uvicorn app.main:app --reload --port 8000
