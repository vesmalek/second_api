from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "How're you?"}

@app.get("/about")
async def get_name():
    return {"name": "Imran"}

@app.get("/status")
async def get_status():
    return {"status": "running"}