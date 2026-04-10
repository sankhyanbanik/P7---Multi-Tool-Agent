from typing import Literal

from pydantic import BaseModel, Field


class AgentQueryRequest(BaseModel):
    """Request body for submitting a user query to the agent."""

    query: str = Field(
        ...,
        min_length=1,
        description="The user's question or instruction for the multi-tool agent.",
        examples=["What are the latest AI news headlines today?"],
    )
    use_direct_routing: bool = Field(
        default=True,
        description="Whether to use the direct-routing fast path for matching queries.",
    )


class AgentQueryResponse(BaseModel):
    """Structured response returned by the agent service."""

    query: str = Field(..., description="Original query received by the service.")
    answer: str = Field(..., description="Final plain-text answer returned by the agent.")
    tools_used: list[str] = Field(
        default_factory=list,
        description="Names of tools used while producing the answer.",
    )
    confidence: Literal["high", "medium", "low"] = Field(
        default="medium",
        description="Confidence estimate for the response.",
    )
    route: Literal["direct", "agent", "fallback"] = Field(
        default="agent",
        description="Execution path used to generate the answer.",
    )


class HealthResponse(BaseModel):
    """Simple health-check response model."""

    status: str = Field(default="ok", description="Health status of the API.")
    message: str = Field(default="Service is running", description="Human-readable status message.")
