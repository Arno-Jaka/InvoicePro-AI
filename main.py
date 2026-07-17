import asyncio
import logging
import threading

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from agent import get_agent
from models import ChatRequest, ChatResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

_agent = None
_agent_lock = threading.Lock()


def _init_agent_background():
    global _agent
    logger.info("Pre-warming AI agent in background...")
    _agent = get_agent()
    logger.info("AI agent ready.")


@asynccontextmanager
async def lifespan(app: FastAPI):
    t = threading.Thread(target=_init_agent_background, daemon=True)
    t.start()
    yield


app = FastAPI(title="InvoicePro AI", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _get_agent():
    global _agent
    if _agent is None:
        logger.info("Initializing AI agent (first request)...")
        _agent = get_agent()
        logger.info("AI agent ready.")
    return _agent


@app.get("/health")
async def health():
    ready = _agent is not None
    return {"status": "ok", "agent_ready": ready}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        agent = _get_agent()
        screen_context = f"The user is currently on the {request.current_screen} screen."
        response = await asyncio.to_thread(
            agent.run, request.message, additional_context=screen_context,
        )
        return ChatResponse(reply=response.content or "I couldn't generate a response. Please try again.")
    except Exception as e:
        logger.exception("Chat error")
        return ChatResponse(reply=f"Sorry, something went wrong: {e}")
