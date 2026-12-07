FROM python:3.11-slim

# Run as a normal user
RUN useradd -m -u 1000 user
WORKDIR /app

COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=user Agents ./Agents
COPY --chown=user Graph ./Graph
COPY --chown=user static ./static
COPY --chown=user config.py router.py app.py mcp_client.py mcp_server.py ./

USER user

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
