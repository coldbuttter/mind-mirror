from datetime import datetime, timezone, timedelta

from openai import OpenAI

from app.config import OPENAI_MODEL, get_openai_api_key
from app.prompts import SYSTEM_PROMPT

KST = timezone(timedelta(hours=9))
WEEKDAYS = ("월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일")


def current_date_korean() -> str:
    now = datetime.now(KST)
    weekday = WEEKDAYS[now.weekday()]
    return f"{now.year}년 {now.month}월 {now.day}일 {weekday}"


def generate_reflection(diary_text: str) -> str:
    api_key = get_openai_api_key()
    if not api_key:
        raise ValueError(
            "OpenAI API 키가 설정되지 않았습니다. "
            "프로젝트 폴더의 .env 파일에 OPENAI_API_KEY=sk-... 를 입력한 뒤 서버를 재시작해 주세요."
        )

    client = OpenAI(api_key=api_key)

    today = current_date_korean()
    user_message = (
        f"오늘 날짜: {today}\n\n"
        f"아래는 사용자의 일기/일상 기록입니다. 위 형식에 맞춰 분석 리포트를 작성해 주세요.\n\n"
        f"---\n{diary_text.strip()}\n---"
    )

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        temperature=0.7,
        max_tokens=4096,
    )

    content = response.choices[0].message.content
    if not content:
        raise RuntimeError("AI 응답이 비어 있습니다.")
    return content.strip()
