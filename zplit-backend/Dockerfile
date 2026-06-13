# Use the official uv image — Python 3.12 + uv preinstalled
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Don't write .pyc files, and stream logs straight to the container (no buffering)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    # Install into the system environment instead of creating a venv
    UV_SYSTEM_PYTHON=1 \
    UV_COMPILE_BYTECODE=1

WORKDIR /code

# --- Dependency layer (cached unless these files change) ---
# Copy only the dependency manifests first so Docker can cache the install step.
COPY pyproject.toml ./
# uv.lock may not exist yet on first build; the wildcard keeps COPY from failing.
COPY uv.lock* ./
RUN uv sync --no-install-project --no-dev

# --- Application layer ---
# Now copy the actual source code. Changing code won't bust the dep cache above.
COPY . .
RUN uv sync --no-dev

EXPOSE 8000

# Run the FastAPI app with uvicorn. --reload is added via docker-compose for dev.
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
