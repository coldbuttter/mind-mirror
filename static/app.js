const diaryEl = document.getElementById("diary");
const charCountEl = document.getElementById("char-count");
const submitBtn = document.getElementById("submit-btn");
const btnLabel = submitBtn.querySelector(".btn-label");
const btnSpinner = submitBtn.querySelector(".btn-spinner");
const errorMsg = document.getElementById("error-msg");
const reportEl = document.getElementById("report");
const placeholderEl = document.getElementById("report-placeholder");
const configBanner = document.getElementById("config-banner");

const MAX_LENGTH = 8000;
const MIN_LENGTH = 10;

marked.setOptions({
  breaks: true,
  gfm: true,
});

diaryEl.addEventListener("input", () => {
  const len = diaryEl.value.length;
  charCountEl.textContent = `${len.toLocaleString()} / ${MAX_LENGTH.toLocaleString()}`;
  charCountEl.style.color = len > MAX_LENGTH ? "#9b3b3b" : "";
});

function setLoading(loading) {
  submitBtn.disabled = loading;
  btnLabel.classList.toggle("hidden", loading);
  btnSpinner.classList.toggle("hidden", !loading);
  btnLabel.textContent = loading ? "분석 중..." : "리플렉션 시작";
}

function showError(message) {
  errorMsg.textContent = message;
  errorMsg.classList.remove("hidden");
}

function hideError() {
  errorMsg.classList.add("hidden");
}

function renderReport(markdown) {
  reportEl.innerHTML = marked.parse(markdown);
  placeholderEl.classList.add("hidden");
  reportEl.classList.remove("hidden");
  reportEl.scrollTop = 0;
}

submitBtn.addEventListener("click", async () => {
  hideError();

  const diary = diaryEl.value.trim();
  if (diary.length < MIN_LENGTH) {
    showError(`최소 ${MIN_LENGTH}자 이상 작성해 주세요.`);
    return;
  }
  if (diary.length > MAX_LENGTH) {
    showError(`${MAX_LENGTH.toLocaleString()}자 이내로 작성해 주세요.`);
    return;
  }

  setLoading(true);

  try {
    const res = await fetch("/api/reflect", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ diary }),
    });

    const data = await res.json().catch(() => ({}));

    if (!res.ok) {
      throw new Error(data.detail || "분석 요청에 실패했습니다.");
    }

    renderReport(data.report);
  } catch (err) {
    showError(err.message || "네트워크 오류가 발생했습니다. 다시 시도해 주세요.");
  } finally {
    setLoading(false);
    btnLabel.textContent = "리플렉션 시작";
  }
});

diaryEl.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
    submitBtn.click();
  }
});

async function checkServerConfig() {
  try {
    const res = await fetch("/api/health");
    if (!res.ok) return;
    const data = await res.json();
    if (!data.api_key_configured) {
      configBanner.classList.remove("hidden");
      submitBtn.disabled = true;
    }
  } catch {
    // 서버 미연결 시 무시
  }
}

checkServerConfig();
