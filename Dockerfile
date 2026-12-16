FROM ghcr.io/ankushkalra/about-ankush-base:1.0.0

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

COPY --from=ghcr.io/astral-sh/uv:0.13.16 /uv /uvx /bin/

COPY --chown=app:app pyproject.toml uv.lock ./

RUN uv sync --locked --no-dev --no-install-project

COPY --chown=app:app src/ ./src

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH=/app/src

CMD ["uvicorn", "about_ankush.main:app", "--host", "0.0.0.0", "--port", "8000"]
