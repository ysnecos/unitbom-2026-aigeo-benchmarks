FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY pyproject.toml README.md LICENSE glama.json server.json smithery.yaml /app/
COPY mcp_server /app/mcp_server
ENTRYPOINT ["python3", "-u", "-m", "mcp_server.server"]
