from fastapi import APIRouter, HTTPException, status
from models.agent_model import AgentRequest
from services import agent_service

router = APIRouter(prefix="/agent", tags=["Deep Agent"])

@router.post("/", status_code=status.HTTP_200_OK)
def execute_agent(request: AgentRequest):
    try:
        result = agent_service.run_agent(request.query)
        return {
            "status": "success",
            "response": result,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))