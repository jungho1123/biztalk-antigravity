const apiBase = window.location.protocol === "file:" ? "http://localhost:8000" : "";
const form = document.getElementById("convertForm");
const inputText = document.getElementById("inputText");
const targetButtons = Array.from(form.querySelectorAll("[data-target]"));
const convertButton = document.getElementById("convertButton");
const errorMessage = document.getElementById("errorMessage");
const emptyResult = document.getElementById("emptyResult");
const loadingMessage = document.getElementById("loadingMessage");
const outputText = document.getElementById("outputText");
const copyButton = document.getElementById("copyButton");
const copyMessage = document.getElementById("copyMessage");

for (const button of targetButtons) {
    button.addEventListener("click", () => {
        for (const target of targetButtons) {
            target.setAttribute("aria-pressed", String(target === button));
        }
    });
}

function setLoading(loading) {
    convertButton.disabled = loading;
    inputText.readOnly = loading;
    for (const button of targetButtons) {
        button.disabled = loading;
    }
    loadingMessage.hidden = !loading;
    emptyResult.hidden = loading || !outputText.hidden;
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.hidden = false;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (convertButton.disabled) {
        return;
    }

    const text = inputText.value;
    const selectedTarget = targetButtons.find(button => button.getAttribute("aria-pressed") === "true");
    if (!text.trim() || !selectedTarget) {
        showError("원문을 입력하고 수신 대상을 선택해 주세요.");
        return;
    }

    errorMessage.hidden = true;
    copyMessage.hidden = true;
    copyButton.disabled = true;
    outputText.textContent = "";
    outputText.hidden = true;
    setLoading(true);

    try {
        const response = await fetch(`${apiBase}/api/convert`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text, target_audience: selectedTarget.dataset.target }),
        });
        const data = await response.json().catch(() => null);

        if (!response.ok || typeof data?.converted_text !== "string" || !data.converted_text.trim()) {
            showError(typeof data?.detail === "string" ? data.detail : "메시지를 변환하지 못했습니다.");
            return;
        }

        outputText.textContent = data.converted_text;
        outputText.hidden = false;
        copyButton.disabled = false;
    } catch {
        showError("서버에 연결할 수 없습니다. 잠시 후 다시 시도해 주세요.");
    } finally {
        setLoading(false);
    }
});

copyButton.addEventListener("click", async () => {
    try {
        await navigator.clipboard.writeText(outputText.textContent);
        copyMessage.textContent = "변환한 메시지를 복사했습니다.";
    } catch {
        copyMessage.textContent = "복사하지 못했습니다. 변환 결과를 선택해 직접 복사해 주세요.";
    }
    copyMessage.hidden = false;
});
