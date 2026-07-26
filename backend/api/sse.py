"""
Server-Sent Events (SSE) router stub for Milestone 6 live status streaming.
"""
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import asyncio

router = APIRouter(prefix="/sse", tags=["SSE"])


@router.get("/status")
async def stream_pipeline_status():
    """Streams real-time pipeline status updates using Server-Sent Events."""
    async def event_generator():
        yield "data: {\"event\": \"ping\", \"status\": \"connected\"}\n\n"
        await asyncio.sleep(1)

    return StreamingResponse(event_generator(), media_type="text/event-stream")
