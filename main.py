from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def data():
    return {"Message": "Data From fast api"}