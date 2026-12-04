from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_upstage import ChatUpstage

from models.schemas import TargetAudience
from prompts.templates import PROMPTS


@lru_cache(maxsize=1)
def _get_chat_model() -> ChatUpstage:
    load_dotenv(Path(__file__).resolve().parents[2] / ".env")
    return ChatUpstage(
        model="solar-pro-4",
        base_url="https://api.upstage.ai/v1",
        temperature=0,
        max_retries=0,
        timeout=30,
    )


async def convert_tone(text: str, target_audience: TargetAudience) -> str:
    response = await _get_chat_model().ainvoke([
        SystemMessage(content=PROMPTS[target_audience]),
        HumanMessage(content=text),
    ])
    converted_text = response.text.strip()
    if not converted_text:
        raise RuntimeError("Upstage returned an empty conversion.")
    return converted_text
