from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Premnath is her000000000"}