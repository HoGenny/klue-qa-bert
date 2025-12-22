# KLUE QA Gradio App 🧠📘

KLUE 기반 **Extractive Question Answering(질의응답)** 모델을 Gradio 웹 UI로 로컬에서 실행하는 프로젝트입니다.  
지문(Context)과 질문(Question)을 입력하면, 모델이 **지문 안에서** 정답 스팬을 찾아 반환합니다.

> ✅ 모델 가중치는 용량 문제로 GitHub에 포함하지 않습니다.  
> 기본적으로 Hugging Face에서 자동 다운로드(또는 로컬 `models/` 우선 사용) 방식으로 운용하는 것을 권장합니다.

---

## ✨ Features

- 🔎 **지문 기반 정답 추출** (Extractive QA)
- 🖥️ **Gradio 웹 UI**로 간단 실행
- 📦 로컬 모델 우선 로드 → 없으면 **Hugging Face 자동 다운로드** (선택 적용)
- 🧪 `notebooks/`로 실험/훈련 히스토리 관리

---

## 🗂️ Project Structure

```
.
├── src/                 # Gradio 앱 진입점 (src/app.py)
├── models/              # 로컬 모델 가중치(깃 무시)
│   └── klue_qa_model/   # (옵션) 로컬 모델 폴더
├── notebooks/           # 실험/훈련 노트북
├── requirements.txt     # 필수 패키지
└── .gitignore
```

---

## ✅ Requirements

- Python **3.10+**
- (권장) 가상환경 사용

---

## ⚙️ Setup

### 1) Create & Activate venv

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install Dependencies
```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
```

---

## 🧠 Model

### Option A) Hugging Face에서 자동 다운로드 (추천)
`src/app.py`에서 모델 ID를 설정해두면, 로컬에 모델이 없어도 실행 시 자동으로 다운로드됩니다.

- HF Model ID: `HoGeeny/klue-qa-model`

> ⚠️ 처음 실행할 때는 모델 다운로드로 인해 시간이 조금 걸릴 수 있습니다.

### Option B) 로컬 모델 사용
로컬에 모델을 직접 두고 싶다면 아래 경로에 배치하세요(이 경우 로컬 모델이 우선 적용됩니다).

```
models/klue_qa_model/
```

일반적으로 아래 파일들이 포함되어야 합니다:
- `config.json`
- `pytorch_model.bin` 또는 `model.safetensors`
- `tokenizer.json` (또는 vocab/merges 등 토크나이저 파일)

---

## ▶️ Run

```bash
python src/app.py
```

실행 후 터미널에 표시되는 로컬 주소(기본: `http://127.0.0.1:7860`)를 브라우저에서 열면 됩니다.

---

## 🧪 Example

- **질문:** 한글은 누가 만들었나요?  
- **지문:** ... 세종대왕이 훈민정음을 창제 ...  
- **출력:** ✅ 정답: 세종대왕

---

## 🧯 Troubleshooting

- `ModuleNotFoundError: gradio`
  ```bash
  python -m pip install -r requirements.txt
  ```

- 모델 로드 에러(`config.json` 없음 등)
  - `models/klue_qa_model/` 경로/파일 구성 확인
  - HF 모델 ID가 올바른지 확인

- 포트 충돌
  - `src/app.py`에서 `launch(server_port=7861)`로 변경

---

## 📌 Notes

- 본 모델은 **지문 안에서만** 정답을 찾는 Extractive QA 방식입니다.
- 긴 지문은 토크나이저 설정에 따라 일부가 잘릴 수 있습니다(`max_length=512`).

---

## 📄 License & Attribution

- Base model: `klue/bert-base`
- Dataset: `klue/klue` (KLUE-MRC)