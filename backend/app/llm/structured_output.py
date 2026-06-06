import json
import re
from collections.abc import Awaitable, Callable
from typing import TypeVar

from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)


def normalize_json(raw: str) -> str:
    value = raw.strip()
    match = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", value, re.DOTALL | re.IGNORECASE)
    return match.group(1) if match else value


async def parse_with_one_repair(
    raw: str,
    schema: type[T],
    repair: Callable[[str], Awaitable[str]],
) -> T:
    try:
        return schema.model_validate(json.loads(normalize_json(raw)))
    except (json.JSONDecodeError, ValidationError) as first_error:
        repaired = await repair(str(first_error))
        return schema.model_validate(json.loads(normalize_json(repaired)))

