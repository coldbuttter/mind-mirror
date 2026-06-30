from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import APIConnectionError, AuthenticationError, RateLimitError
from pydantic import BaseModel, Field

from app.config import is_api_key_configured
from app.reflection import generate_reflection

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(
    title="Mind Mirror",
    description="감정 + 관계 리플렉션 에이전트",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ReflectRequest(BaseModel):
    diary: str = Field(..., min_length=10, max_length=8000, description="일기 또는 일상 기록")


class ReflectResponse(BaseModel):
    report: str


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "api_key_configured": is_api_key_configured(),
    }


@app.post("/api/reflect", response_model=ReflectResponse)
def reflect(body: ReflectRequest):
    try:
        report = generate_reflection(body.diary)
        return ReflectResponse(report=report)
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except AuthenticationError as exc:
        raise HTTPException(
            status_code=401,
            detail="OpenAI API 키가 올바르지 않습니다. set-api-key.bat 으로 키를 다시 설정해 주세요.",
        ) from exc
    except RateLimitError as exc:
        msg = str(exc).lower()
        if "insufficient_quota" in msg or "quota" in msg:
            detail = (
                "OpenAI 사용 한도/잔액이 부족합니다. "
                "https://platform.openai.com/settings/organization/billing 에서 "
                "결제 수단 등록 또는 크레딧 충전 후 다시 시도해 주세요."
            )
        else:
            detail = "OpenAI 요청 한도에 도달했습니다. 잠시 후 다시 시도해 주세요."
        raise HTTPException(status_code=429, detail=detail) from exc
    except APIConnectionError as exc:
        raise HTTPException(
            status_code=503,
            detail="OpenAI 서버에 연결할 수 없습니다. 인터넷 연결을 확인해 주세요.",
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"분석 중 오류가 발생했습니다: {type(exc).__name__}",
        ) from exc


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
