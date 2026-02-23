from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
import uvicorn
from routers import search_router, agent_router

app = FastAPI(title="Internet Search Tool API")

app.include_router(search_router.router)
app.include_router(agent_router.router)


@app.get("/")
def health():
    return {"message": "Search API is running"}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)