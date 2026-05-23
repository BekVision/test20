from fastapi import FastAPI

app = FastAPI()

@app.get("/catalog")
async def get_all():
    return "All catalog"
