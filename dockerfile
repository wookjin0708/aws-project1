FROM python:3.11 

WORKDIR /app

# 1. 의존성 설치 환경 구축 및 인증서 설치
# apt-get install 시 'ca-certificates'가 인증서 문제를 해결합니다.
# curl은 설치가 실패했을 때 디버깅 용도로만 남겨두고, apt-get 명령은 pip 설치 이전에 실행되어야 합니다.
RUN apt-get update && \
    apt-get install -y --no-install-recommends ca-certificates curl && \
    rm -rf /var/lib/apt/lists/*

# 2. requirements.txt 복사 (한 번만)
COPY requirements.txt .

# 3. Pip 설치 및 Flask 설치
# Gunicorn 없이 진행하기로 했으므로, CMD는 python app.py를 사용합니다.
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 4. 애플리케이션 코드 복사
COPY . .

EXPOSE 5000 

CMD ["python", "app.py"]