# Mind Mirror

오늘의 일기와 일상 기록을 바탕으로 **감정 치유**와 **관계 리플렉션**을 제공하는 AI 웹 앱입니다.

---

## 🔑 API 키 설정 (필수)

오류 `OPENAI_API_KEY 환경 변수가 설정되지 않았습니다` 가 나오면 아래 순서를 따르세요.

### 1. OpenAI API 키 발급

1. [OpenAI API Keys](https://platform.openai.com/api-keys) 접속
2. **Create new secret key** 클릭
3. 생성된 `sk-...` 키 복사 (한 번만 표시됩니다)

### 2. `.env` 파일에 키 입력

프로젝트 폴더 `mind-mirror` 안의 `.env` 파일을 열고:

```
OPENAI_API_KEY=sk-여기에-실제-키-붙여넣기
OPENAI_MODEL=gpt-4o-mini
```

Windows에서 빠른 설정:

```powershell
cd C:\Users\user\Projects\mind-mirror
.\setup.ps1
```

### 3. 서버 재시작

`.env` 를 수정한 뒤에는 **반드시 서버를 껐다가 다시 켜야** 합니다.

```powershell
py run.py
```

브라우저: [http://localhost:8000](http://localhost:8000)

---

## 🌐 웹사이트로 공유 (배포)

로컬(`localhost`)은 본인 PC에서만 접속 가능합니다. 다른 사람과 공유하려면 클라우드에 배포하세요.

### Render 배포 (무료, 추천)

**준비:** GitHub 계정, [Render](https://render.com) 계정, OpenAI API 키

#### Step 1 — GitHub에 코드 올리기

```powershell
cd C:\Users\user\Projects\mind-mirror
git init
git add .
git commit -m "Initial commit: Mind Mirror"
```

GitHub에서 새 저장소(예: `mind-mirror`)를 만든 뒤:

```powershell
git remote add origin https://github.com/본인아이디/mind-mirror.git
git branch -M main
git push -u origin main
```

> `.env` 파일은 `.gitignore`에 포함되어 있어 GitHub에 올라가지 않습니다. (API 키가 유출되지 않도록 안전합니다)

#### Step 2 — Render에서 배포

1. [render.com](https://render.com) → **Sign Up** (GitHub 연동)
2. **New +** → **Web Service**
3. GitHub 저장소 `mind-mirror` 선택
4. 설정:
   - **Language:** Docker
   - **Name:** mind-mirror (원하는 이름)
   - **Plan:** Free
5. **Environment Variables** 추가:
   - `OPENAI_API_KEY` = `sk-...` (실제 키)
   - `OPENAI_MODEL` = `gpt-4o-mini` (선택)
6. **Create Web Service** 클릭

5~10분 후 `https://mind-mirror-xxxx.onrender.com` 같은 URL이 생성됩니다. 이 주소를 공유하면 누구나 사용할 수 있습니다.

#### Blueprint로 한 번에 배포 (선택)

저장소에 `render.yaml`이 포함되어 있습니다. Render에서 **New + → Blueprint** 로 저장소를 연결하면 설정이 자동 적용됩니다. 배포 시 `OPENAI_API_KEY`만 입력하면 됩니다.

### Railway 배포 (대안)

1. [railway.app](https://railway.app) → GitHub 저장소 연결
2. **Variables** → `OPENAI_API_KEY` 추가
3. Deploy 후 생성된 URL 공유

---

## 로컬 실행 (개발용)

```powershell
cd C:\Users\user\Projects\mind-mirror
pip install -r requirements.txt
# .env 에 API 키 설정 후
py run.py
```

---

## 주의사항

- **API 키는 절대 GitHub에 올리지 마세요.** Render/Railway의 Environment Variables에만 넣으세요.
- OpenAI API는 사용량에 따라 **요금이 부과**됩니다. [Usage 대시보드](https://platform.openai.com/usage)에서 확인하세요.
- Mind Mirror는 **전문 심리 상담을 대체하지 않습니다**.

## 기술 스택

- Backend: FastAPI, OpenAI API
- Frontend: HTML, CSS, JavaScript
- 배포: Docker, Render / Railway
