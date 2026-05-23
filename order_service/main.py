from fastapi import FastAPI

app = FastAPI()

@app.get("/order")
async def get_all():
    return "All order"

