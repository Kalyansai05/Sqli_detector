# sqli-detector

Simple SQL Injection Payload Detector (ML + rules)

## Quick start (local)

1. Create & activate virtual environment:
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1

2. Install:
pip install --upgrade pip
pip install -r requirements.txt

3. Generate dataset:
python -m src.create_dataset

4. Train:
python -m src.train_model

5. Run API:
uvicorn src.serve_fastapi:app --reload --port 8000

6. Test:
curl -X POST "http://127.0.0.1:8000/predict" -H "Content-Type: application/json" \
 -d '{"text":"\' OR 1=1 --"}'
