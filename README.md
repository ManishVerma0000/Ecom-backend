# FastAPI Project

A simple FastAPI application with a basic endpoint and user controller setup.

## Run

Activate the virtual environment and start the app with uvicorn:

```powershell
cd c:\mlops\fastapi
.\env\Scripts\Activate.ps1
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Then open `http://127.0.0.1:8000/test` in your browser or use the automatic docs at `http://127.0.0.1:8000/docs`.
