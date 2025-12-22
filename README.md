## KLUE QA Gradio App

Gradio 앱으로 KLUE 기반 질의응답 모델을 로컬에서 실행합니다. 모델 가중치는 용량 문제로 저장소에 포함하지 않고 `models/` 아래에 둡니다.

### 구조
```
.
├── src/               # Gradio 앱 진입점
├── models/            # 로컬 모델 가중치(깃 무시)
├── notebooks/         # 실험/훈련 노트북
├── requirements.txt   # 필수 패키지
└── .gitignore
```

### 준비
1) 파이썬 3.10+ 가상환경 생성 후 활성화  
2) 패키지 설치: `pip install -r requirements.txt`  
3) 모델 가중치를 `models/klue_qa_model/` 위치에 둡니다. (예: Hugging Face에서 다운로드하거나 기존 체크포인트 복사)

### 실행
```
python src/app.py
```
실행 후 터미널에 표시되는 로컬 주소(기본 http://127.0.0.1:7860)를 브라우저에서 엽니다.
