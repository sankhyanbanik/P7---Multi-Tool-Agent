from functools import lru_cache

from fastapi import APIRouter, HTTPException

from app.schemas.request_models import (
    AgentQueryRequest,
    AgentQueryResponse,
    HealthResponse,
)
from app.services.agent_service import AgentService
from app.services.guardrail_service import GuardrailService

router = APIRouter(prefix="/api", tags=["agent"])


@lru_cache(maxsize=1)
def get_agent_service() -> AgentService:
    return AgentService()


@lru_cache(maxsize=1)
def get_guardrail_service() -> GuardrailService:
    return GuardrailService()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok", message="Service is running")


@router.post("/query", response_model=AgentQueryResponse)
def run_agent(request: AgentQueryRequest) -> AgentQueryResponse:
    try:
        guardrail = get_guardrail_service()
        allowed, processed_query = guardrail.process_input(request.query)

        if not allowed:
            raise HTTPException(status_code=400, detail=processed_query)

        result = get_agent_service().run_structured(
            processed_query,
            use_direct_routing=request.use_direct_routing,
        )
        result["answer"] = guardrail.process_output(result["answer"])

        return AgentQueryResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
