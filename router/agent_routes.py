from fastapi import APIRouter
from schemas.agent_schema import AgentRequest
from services.agent_service import run_agent

router = APIRouter()


@router.post("/run_sample_ai_agent")
async def run_sample_ai_agent(data: AgentRequest):
    result = await run_agent(data.prompt)
    return {"response": result}
