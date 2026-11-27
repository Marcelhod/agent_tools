from fastapi import FastAPI

app = FastAPI(title="hr-agent")

@app.get("/")
def read_root():
    return {"message": "Hello from hr-agent"}
