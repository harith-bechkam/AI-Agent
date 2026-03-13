from fastapi import FastAPI
from router.agent_routes import router as agent_router

app = FastAPI(title="AI Agent API")

app.include_router(agent_router, prefix="/agent")
