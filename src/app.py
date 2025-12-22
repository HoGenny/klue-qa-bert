from pathlib import Path

import gradio as gr
import torch
from transformers import AutoModelForQuestionAnswering, AutoTokenizer

# === Model source (local first, fallback to Hugging Face) ===
BASE_DIR = Path(__file__).resolve().parent.parent
LOCAL_MODEL_DIR = BASE_DIR / "models" / "klue_qa_model"
HF_MODEL_ID = "HoGeeny/klue-qa-model"

MODEL_SOURCE = str(LOCAL_MODEL_DIR) if LOCAL_MODEL_DIR.exists() else HF_MODEL_ID

# device 설정 (GPU 있으면 cuda, 없으면 cpu)
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# 모델/토크나이저 로드
tokenizer = AutoTokenizer.from_pretrained(MODEL_SOURCE)
model = AutoModelForQuestionAnswering.from_pretrained(MODEL_SOURCE).to(DEVICE)
model.eval()


def answer_question(question: str, context: str) -> str:
    if not question.strip() or not context.strip():
        return "⚠️ 질문과 지문을 모두 입력해주세요!"

    inputs = tokenizer(
        question,
        context,
        return_tensors="pt",
        truncation=True,
        max_length=512,
    )
    # 입력 텐서를 device로 이동
    inputs = {k: v.to(DEVICE) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)

    start = int(torch.argmax(outputs.start_logits, dim=-1))
    end = int(torch.argmax(outputs.end_logits, dim=-1))
    if end < start:
        end = start

    answer_ids = inputs["input_ids"][0][start : end + 1]
    answer = tokenizer.decode(answer_ids, skip_special_tokens=True).strip()

    if not answer:
        return "❗ 정답을 찾지 못했어요. 지문을 더 자세히 넣어보세요."
    return f"✅ 정답: {answer}"


title = "📘 KLUE 기반 질문응답 시스템"
description = f"""
지문과 질문을 입력하면, 모델이 지문에서 정답을 찾아드립니다.<br>
<small>
- 모델 소스: <b>{MODEL_SOURCE}</b><br>
- 실행 디바이스: <b>{DEVICE}</b><br>
⚠️ 본 모델은 입력된 지문 안에서만 정답을 찾을 수 있습니다.
</small>
"""

examples = [
    [
        "한글은 누가 만들었나요?",
        "한국어를 표기하기 위해 만들어진 한글은 세종대왕이 훈민정음(訓民正音)이라는 이름으로 창제했습니다. 1443년에 만들어진 훈민정음은 3년 후인 1446년에 반포되어 널리 사용되기 시작했습니다.",
    ],
    [
        "한강대교 아래 섬은 무엇인가요?",
        "한강대교(漢江大橋)는 서울특별시 용산구와 동작구를 잇는 교량이다. 다리 아래로는 노들섬이 있다.",
    ],
]

interface = gr.Interface(
    fn=answer_question,
    inputs=[
        gr.Textbox(label="📝 질문", lines=1, placeholder="예: 한글은 누가 만들었나요?"),
        gr.Textbox(label="📚 지문", lines=7, placeholder="예: 세종대왕은 조선 시대의 왕으로..."),
    ],
    outputs=gr.Textbox(label="결과"),
    title=title,
    description=description,
    examples=examples,
)

if __name__ == "__main__":
    interface.launch(theme=gr.themes.Soft())