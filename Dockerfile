FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS build
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
# Dependencies change less often than code, so they get their own layer.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --extra claude --no-install-project
COPY README.md LICENSE ./
COPY src src
RUN uv sync --frozen --no-dev --extra claude --no-editable

FROM python:3.12-slim-bookworm
RUN useradd --create-home app && mkdir /cache /docs && chown app /cache
COPY --from=build /app/.venv /app/.venv
ENV PATH=/app/.venv/bin:$PATH ASKDOCS_CACHE=/cache
USER app
VOLUME /cache
EXPOSE 8000
ENTRYPOINT ["askdocs"]
CMD ["serve", "/docs", "--host", "0.0.0.0"]
