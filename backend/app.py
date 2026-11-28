from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health():
    return {
        "message": "Runbookify AI API Running"
    }