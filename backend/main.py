from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Dubai PropTech API is running"}