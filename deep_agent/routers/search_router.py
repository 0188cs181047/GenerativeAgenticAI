from fastapi import APIRouter, HTTPException
from models.search_model import SearchRequest
from services import search_service

router = APIRouter(prefix="/search", tags=["Search"])

@router.post("/")
def search(request: SearchRequest):
    try:
        results = search_service.internet_search(
            query=request.query,
            max_results=request.max_results,
            topic=request.topic,
            include_raw_content=request.include_raw_content,
        )
        return {
            "status": "success",
            "data": results,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))