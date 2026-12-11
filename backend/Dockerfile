FROM python:3.12-slim
WORKDIR /app

RUN pip install --no-cache-dir pdm
COPY pyproject.toml pdm.lock README.md ./
COPY src ./src

RUN iconv -f CP1251 -t UTF-8 README.md -o /tmp/readme && mv /tmp/readme README.md
RUN pdm install --prod

ENTRYPOINT ["pdm", "run", "python", "-m", "user_backend"]
