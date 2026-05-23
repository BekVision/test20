from fastapi import FastAPI

app = FastAPI()

@app.get("/user")
async def get_all():
    raise ValueError("something")
    # return "All user"
