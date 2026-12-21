# ai-shorts-maker

코딩을 모르는 사람이 AI와 함께 만든 유튜브 쇼츠 제작 도구입니다.

## 1. 슬라이드 쇼츠 (`make.py`)
대본(JSON)을 받아 장면마다 그림을 만들고, 윈도우 기본 한국어 음성으로 읽어 세로 영상으로 이어 붙입니다.

```
SCRIPT=scripts/03-폰으로AI비서.json OUT=결과.mp4 python make.py
```
필요: Python, Pillow, ffmpeg, Windows (한국어 음성 "Heami").

## 2. 로컬 AI 사진 쇼츠 (`local-ai/make_ai_short.py`)
구형 그래픽카드(GTX 1650, 4GB)에서 SD-Turbo로 사진을 그리고, 확대·이동 효과와 장면 전환을 넣어 영상으로 만듭니다.

```
python local-ai/make_ai_short.py local-ai/tent.json 결과.mp4
```
필요: PyTorch(CUDA), diffusers, ffmpeg.

결과 영상, 생성된 사진, 모델 파일은 저장소에 넣지 않습니다.
