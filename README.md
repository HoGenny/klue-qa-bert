<picture><source media="(prefers-color-scheme: dark)" srcset="docs/cover-dark.webp" /><img src="docs/cover-light.webp" width="100%" alt="KLUE 기반 질문응답 시스템: 지문과 질문을 입력하면 정답(세종대왕)을 찾아 주는 Gradio 데모 화면" /></picture>

**지문과 질문을 넣으면 지문 안에서 답의 위치를 찾아 주는 한국어 질의응답 모델입니다.**

> 2024.05 ~ 2024.06 · 개인 프로젝트 · 자연어처리 수업 기말 프로젝트

한국어 BERT(`beomi/kcbert-base`)를 KLUE-MRC 데이터로 파인튜닝한 추출형(Extractive) 질의응답 모델을 Gradio 웹 화면에서 실행합니다. 데이터 전처리부터 학습, 데모까지 혼자 구현했습니다.

모델 가중치는 용량 때문에 저장소에 넣지 않았습니다. 실행하면 Hugging Face에서 자동으로 받습니다.

## 주요 기능

- **지문 기반 정답 추출:** 지문 안에서 질문에 맞는 구간을 찾아 답으로 돌려줍니다.
- **Gradio 웹 화면:** 지문과 질문을 입력하는 간단한 데모를 로컬에서 띄웁니다.
- **모델 불러오기:** 로컬 `models/` 폴더에 모델이 있으면 먼저 쓰고, 없으면 Hugging Face에서 받습니다.
- **실험 기록:** 학습과 실험 과정을 `notebooks/`에 남겨 두었습니다.

## 기술 스택

| 구분 | 사용 기술 |
| :--- | :--- |
| 언어 | Python 3.10 이상 |
| 모델 | `beomi/kcbert-base`, Hugging Face Transformers, PyTorch |
| 데이터 | KLUE-MRC v1.1 (학습 17,554개, 검증 5,841개 질문) |
| 학습 환경 | Google Colab GPU, fp16 |
| 데모 | Gradio |

## 실행 방법

1. **가상환경 만들기**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .\.venv\Scripts\Activate.ps1
   ```

2. **패키지 설치**

   ```bash
   python -m pip install -U pip
   python -m pip install -r requirements.txt
   ```

3. **실행**

   ```bash
   python src/app.py
   ```

   터미널에 나오는 주소(기본 `http://127.0.0.1:7860`)를 브라우저로 엽니다. 처음 실행할 때는 모델을 받느라 시간이 조금 걸립니다.

**예시**

- 질문: 한글은 누가 만들었나요?
- 지문: … 세종대왕이 훈민정음을 창제 …
- 출력: 세종대왕

## 폴더 구조

```text
klue-qa-bert/
├── src/app.py           # Gradio 앱
├── models/              # 로컬 모델 가중치 (git에서 제외)
│   └── klue_qa_model/
├── notebooks/           # 학습·실험 노트북
└── requirements.txt
```

## 학습

`notebooks/전체소스.ipynb`에 전처리부터 학습까지 전체 과정이 있습니다.

- **긴 지문 나누기:** 질문은 그대로 두고 지문만 300토큰씩, 128토큰을 겹쳐 가며 잘랐습니다. 답이 없는 조각은 시작·끝을 `[CLS]` 토큰으로 두어 학습합니다.
- **설정:** Hugging Face `Trainer`, 학습률 5e-5, 배치 16, 3 epoch, fp16 (Colab GPU에서 약 15분)

| Epoch | 학습 손실 | 검증 손실 |
| :---: | :---: | :---: |
| 1 | 1.0713 | **1.1480** |
| 2 | 0.5584 | 1.4086 |
| 3 | 0.1896 | 2.0765 |

검증 손실이 2 epoch부터 늘어 과적합이 생겼습니다. `load_best_model_at_end`로 검증 손실이 가장 낮은 1 epoch 모델을 최종 모델로 저장했습니다.

## 모델

- **Hugging Face (기본):** `src/app.py`에 설정된 모델 ID `HoGeeny/klue-qa-model`을 실행할 때 자동으로 받습니다.
- **로컬 모델:** `models/klue_qa_model/`에 `config.json`, `pytorch_model.bin` 또는 `model.safetensors`, 토크나이저 파일을 두면 이 모델을 먼저 씁니다.
- 지문 안에서만 답을 찾는 방식이라, 지문에 없는 답은 낼 수 없습니다.
- 토크나이저 설정(`max_length=512`)보다 긴 지문은 뒷부분이 잘릴 수 있습니다.

## 문제 해결

| 증상 | 해결 |
| :--- | :--- |
| `ModuleNotFoundError: gradio` | `python -m pip install -r requirements.txt` |
| 모델 로드 오류 (`config.json` 없음 등) | `models/klue_qa_model/` 파일 구성이나 Hugging Face 모델 ID 확인 |
| 포트 충돌 | `src/app.py`에서 `launch(server_port=7861)`처럼 다른 포트로 변경 |

## 참고

- 베이스 모델: [`beomi/kcbert-base`](https://huggingface.co/beomi/kcbert-base)
- 데이터셋: [`klue/klue`](https://huggingface.co/datasets/klue/klue) (KLUE-MRC)
