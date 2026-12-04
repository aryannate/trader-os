# One Python image; api, ingest and engine run it with different commands.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 TZ=UTC \
    UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/opt/venv
WORKDIR /srv
COPY pyproject.toml uv.lock .python-version ./
# Optional build secret "extra_ca": a CA bundle for networks behind a TLS-inspecting
# proxy. Not needed on normal networks; never copied into the image.
RUN --mount=type=secret,id=extra_ca,required=false \
    if [ -s /run/secrets/extra_ca ]; then \
      export SSL_CERT_FILE=/run/secrets/extra_ca PIP_CERT=/run/secrets/extra_ca; fi \
    && pip install --no-cache-dir uv==0.11.32 \
    && uv sync --frozen --no-dev --no-install-project
COPY app ./app
COPY config ./config

ENV PATH=/opt/venv/bin:$PATH
RUN useradd --system --uid 10001 flowboard
USER flowboard
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
