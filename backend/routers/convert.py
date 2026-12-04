import logging
from collections.abc import Callable

from fastapi import APIRouter, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.routing import APIRoute
from pydantic import BaseModel

from models.schemas import ConvertRequest, ConvertResponse
from services.tone_converter import convert_tone


logger = logging.getLogger(__name__)


class _ErrorResponse(BaseModel):
    detail: str


class _ConversionRoute(APIRoute):
    def get_route_handler(self) -> Callable:
        route_handler = super().get_route_handler()

        async def handle(request: Request) -> Response:
            try:
                return await route_handler(request)
            except RequestValidationError as error:
                detail = "입력 내용과 수신 대상을 확인해주세요."
                if any(
                    issue["type"] == "missing" and issue["loc"] == ("body", "text")
                    for issue in error.errors()
                ):
                    detail = "text 필드는 필수입니다."
                raise HTTPException(status_code=422, detail=detail) from None

        return handle


router = APIRouter(route_class=_ConversionRoute)


@router.post(
    "/convert",
    response_model=ConvertResponse,
    responses={422: {"model": _ErrorResponse}, 500: {"model": _ErrorResponse}},
)
async def convert(request: ConvertRequest) -> ConvertResponse:
    try:
        converted_text = await convert_tone(request.text, request.target_audience)
    except Exception as error:
        logger.warning("Tone conversion failed (%s)", type(error).__name__)
        raise HTTPException(
            status_code=500, detail="LLM API 호출 중 오류가 발생했습니다."
        ) from None

    return ConvertResponse(
        converted_text=converted_text,
        target_audience=request.target_audience,
        original_text=request.text,
    )
