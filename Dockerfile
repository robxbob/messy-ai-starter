FROM python:3.11-slim
RUN pip install ollama streamlit mcp asyncio
COPY app.py .
CMD ["streamlit", "run", "app.py"]