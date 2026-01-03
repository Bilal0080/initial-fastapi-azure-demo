from fastapi import FastAPI

app = FastAPI()  # ← This line is REQUIRED and must be named "app"


@app.get("/")
def read_root():
    return {"Hello": "World"}