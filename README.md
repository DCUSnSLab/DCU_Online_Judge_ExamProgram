# DCU Online Judge Exam Program

DCU Code 온라인 저지 시험용 웹 브라우저 프로그램

## 설치

```bash
pip install -r requirements.txt
```

## 환경 설정

1. `.env.example` 파일을 `.env`로 복사
2. `.env` 파일에서 환경에 맞게 URL 설정

```bash
# .env
ENV=production
DCU_CODE_URL=http:/code.cu.ac.kr
WINDOW_WIDTH=1200
WINDOW_HEIGHT=800
```

## 실행

```bash
python3 main.py
```